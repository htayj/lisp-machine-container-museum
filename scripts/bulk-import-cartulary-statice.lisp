(in-package "STATICE-USER")

(define-schema nh-bulk-graph (nh-node nh-assertion nh-record nh-import-state))

(define-entity-type nh-node ()
  ((qid string :unique t :inverse nh-node-by-qid :inverse-index-exact t)
   (ordinal integer)
   (label string)
   (kind string)
   (summary string)
   (meta-kind string)
   (stub-p scl:boolean)
   (canonical-json string)
   (json-parts integer)))

(define-entity-type nh-assertion ()
  ((id string :unique t :inverse nh-assertion-by-id :inverse-index-exact t)
   (ordinal integer)
   (subject nh-node)
   (target nh-node)
   (predicate string)
   (status string)
   (value-kind string)
   (text-value string)
   (text-parts integer)
   (integer-value integer)
   (boolean-value scl:boolean)
   (source-ref string)
   (anchor-ids string)
   (anchor-parts integer)
   (properties string)
   (property-parts integer)
   (canonical-json string)
   (json-parts integer)))

(define-entity-type nh-record ()
  ((key string :unique t :inverse nh-record-by-key :inverse-index-exact t)
   (ordinal integer)
   (kind string)
   (owner-key string)
   (field string)
   (text string)
   (parts integer)))

(define-entity-type nh-import-state ()
  ((name string :unique t :inverse nh-import-state-by-name :inverse-index-exact t)
   (digest string)
   (completed integer)))

(defun bulk-required (value description key)
  (or value (error "No ~A for ~S" description key)))

(defun bulk-find (type attribute key)
  ;; Statice 466 generates broken direct scalar inverse readers. Use the
  ;; supported function-level query path on the same unique attribute.
  (block found
    (for-each* #'(lambda (entity) (return-from found entity))
               type :where (list attribute 'equal key) :count 1)
    nil))

(defun bulk-node (qid)
  (bulk-required (bulk-find 'nh-node 'nh-node-qid qid) "NH-NODE" qid))

(defun bulk-insert-row (row)
  (cond
    ((string= (first row) "node")
     (destructuring-bind (tag qid ordinal label kind summary meta-kind stub json parts) row
       (declare (ignore tag))
       (make-nh-node :qid qid :ordinal ordinal :label label :kind kind :summary summary
                     :meta-kind meta-kind :stub-p stub :canonical-json json :json-parts parts)))
    ((string= (first row) "assertion")
     (destructuring-bind (tag id ordinal subject target predicate status kind
                          text text-parts number bool source anchors anchor-parts
                          properties property-parts json json-parts) row
       (declare (ignore tag))
       (let ((entry (make-nh-assertion
                      :id id :ordinal ordinal :subject (bulk-node subject)
                      :predicate predicate :status status :value-kind kind
                      :text-value text :text-parts text-parts :integer-value number
                      :boolean-value bool :source-ref source :anchor-ids anchors
                      :anchor-parts anchor-parts :properties properties :property-parts property-parts
                      :canonical-json json :json-parts json-parts)))
         (unless (string= target "")
           (setf (nh-assertion-target entry) (bulk-node target))))))
    ((string= (first row) "record")
     (destructuring-bind (tag key ordinal kind owner field text parts) row
       (declare (ignore tag))
       (make-nh-record :key key :ordinal ordinal :kind kind :owner-key owner :field field
                       :text text :parts parts)))
    (t (error "Unknown Statice bulk row type ~S" (first row)))))

(defun bulk-readback-row (row)
  (let ((kind (first row))
        (key (second row)))
    (cond
      ((string= kind "node")
       (let ((node (bulk-node key)))
         (list kind (nh-node-qid node) (nh-node-ordinal node) (nh-node-label node)
               (nh-node-kind node) (nh-node-summary node) (nh-node-meta-kind node)
               (nh-node-stub-p node) (nh-node-canonical-json node) (nh-node-json-parts node))))
      ((string= kind "assertion")
       (let* ((fact (bulk-required (bulk-find 'nh-assertion 'nh-assertion-id key) "NH-ASSERTION" key))
              (subject (nh-assertion-subject fact))
              (target (nh-assertion-target fact)))
         (list kind (nh-assertion-id fact) (nh-assertion-ordinal fact)
               (nh-node-qid subject) (if target (nh-node-qid target) "")
               (nh-assertion-predicate fact) (nh-assertion-status fact)
               (nh-assertion-value-kind fact) (nh-assertion-text-value fact)
               (nh-assertion-text-parts fact) (nh-assertion-integer-value fact)
               (nh-assertion-boolean-value fact) (nh-assertion-source-ref fact)
               (nh-assertion-anchor-ids fact) (nh-assertion-anchor-parts fact)
               (nh-assertion-properties fact) (nh-assertion-property-parts fact)
               (nh-assertion-canonical-json fact) (nh-assertion-json-parts fact))))
      ((string= kind "record")
       (let ((record (bulk-required (bulk-find 'nh-record 'nh-record-key key) "NH-RECORD" key)))
         (list kind (nh-record-key record) (nh-record-ordinal record) (nh-record-kind record)
               (nh-record-owner-key record) (nh-record-field record)
               (nh-record-text record) (nh-record-parts record))))
      (t (error "Unknown Statice bulk row type ~S" kind)))))

(defun bulk-read-manifest (pathname)
  (with-open-file (stream pathname :direction :input)
    (let ((*read-eval* nil))
      (destructuring-bind (version digest shards totals) (read stream)
        (unless (and (string= version "statice-bulk-v1")
                     (= (length totals) 3)
                     (= (apply #'+ totals) (reduce #'+ shards :key #'second :initial-value 0))
                     (eq (read stream nil :eof) :eof))
          (error "Invalid bulk manifest ~A" pathname))
        (values digest shards totals)))))

(defun bulk-shard-reader (stream)
  (let ((header (read stream nil :bulk-end-of-shard))
        (first-p t))
    (cond
      ((eq header :bulk-packed-lz4)
       (unless (fboundp 'bulk-packed-next)
         (error "Load bulk-read-packed-statice.lisp before reading packed input"))
       (bulk-packed-next stream))
      ((eq header :bulk-end-of-shard)
       (error "Empty bulk shard"))
      (t
       #'(lambda (&optional (eof-error-p t) eof-value)
           (if first-p
               (progn (setf first-p nil) header)
             (read stream eof-error-p eof-value)))))))

(defun bulk-walk (pathname shards skip size max-batches progress-every verb function)
  ;; Read all input outside transaction scope. A failed transaction leaves its
  ;; rows and durable progress marker together at the preceding commit.
  (let ((completed skip)
        (batches 0)
        (*read-eval* nil))
    (dolist (shard shards)
      (destructuring-bind (name length) shard
        (cond
          ((>= skip length) (decf skip length))
          (t
           (with-open-file (stream (fs:merge-pathnames name pathname) :direction :input)
             (let ((next-row (bulk-shard-reader stream)))
               (dotimes (index skip) (funcall next-row))
               (loop while (< skip length)
                     do (let* ((batch-size (min size (- length skip)))
                               (rows (loop repeat batch-size collect (funcall next-row)))
                               (next (+ completed batch-size)))
                          (funcall function rows next)
                          (setf completed next)
                          (incf skip batch-size)
                          (incf batches)
                          (when (or (= batches 1) (zerop (mod batches progress-every)))
                            (format t "~&BULK ~A ~D rows after ~D batches in this call.~%"
                                    verb completed batches)
                            (finish-output))
                          (when (and max-batches (= batches max-batches))
                            (return-from bulk-walk completed))))
               (unless (eq (funcall next-row nil :eof) :eof)
                 (error "Extra input rows after manifest length in ~A" name))))
           (setf skip 0)))))
    completed))


(defun bulk-state ()
  (bulk-required (bulk-find 'nh-import-state 'nh-import-state-name "snapshot") "bulk import state" "snapshot"))

(defun bulk-origin (digest)
  (let ((state (bulk-state)))
    (unless (string= digest (nh-import-state-digest state))
      (error "The manifest digest differs from the database import digest"))
    state))

(defun bulk-configure (batch-size progress-every max-batches)
  (check-type batch-size (integer 1 250))
  (check-type progress-every (integer 1))
  (check-type max-batches (or null (integer 1))))

(defun bulk-import (database manifest-path &key (batch-size 160) (progress-every 10)
                                               max-batches resume)
  (bulk-configure batch-size progress-every max-batches)
  (multiple-value-bind (digest shards totals) (bulk-read-manifest manifest-path)
    (unless resume
      (make-database database 'nh-bulk-graph)
      (with-database (db database)
        (with-transaction ()
          (make-nh-import-state :name "snapshot" :digest digest :completed 0))))
    (with-database (db database)
      (let* ((start (with-transaction () (nh-import-state-completed (bulk-origin digest))))
             (total (apply #'+ totals)))
        (unless (<= 0 start total)
          (error "Import checkpoint ~D falls outside expected rows 0 to ~D" start total))
        (let ((completed
                (bulk-walk manifest-path shards start batch-size max-batches progress-every "imported"
                           #'(lambda (rows next)
                               (with-transaction ()
                                 (let ((state (bulk-origin digest)))
                                   (unless (= (nh-import-state-completed state)
                                              (- next (length rows)))
                                     (error "Import checkpoint moved during this call"))
                                   (dolist (row rows) (bulk-insert-row row))
                                   (setf (nh-import-state-completed state) next)))))))
          (list :imported completed :total total :complete (= completed total)))))))

(defun bulk-verify (database manifest-path &key (batch-size 160) (progress-every 25))
  (bulk-configure batch-size progress-every nil)
  (multiple-value-bind (digest shards totals) (bulk-read-manifest manifest-path)
    (let ((total (apply #'+ totals)))
      (with-database (db database)
        (with-transaction ()
          (unless (= total (nh-import-state-completed (bulk-origin digest)))
            (error "This snapshot import has not reached its final checkpoint"))
          (let ((actual (list (count-entities* 'nh-node)
                              (count-entities* 'nh-assertion)
                              (count-entities* 'nh-record))))
            (unless (equal totals actual)
              (error "Bulk entity counts differ: expected ~S, got ~S" totals actual))))
        (bulk-walk manifest-path shards 0 batch-size nil progress-every "verified"
                   #'(lambda (rows next)
                       (declare (ignore next))
                       (with-transaction ()
                         (dolist (row rows)
                           (let ((actual (bulk-readback-row row)))
                             (unless (equal actual row)
                               (error "Readback differs on ~S: expected ~S, got ~S"
                                      (subseq row 0 3) row actual)))))))
        (list :verified total :node-assertion-record totals :snapshot-sha256 digest)))))

(defun bulk-read-fragments (key field first parts)
  (with-output-to-string (stream)
    (write-string first stream)
    (loop for part from 1 below parts
          for fragment-key = (format nil "~A/~A/~D" key field part)
          for fragment = (bulk-required (bulk-find 'nh-record 'nh-record-key fragment-key) "continuation" fragment-key)
          do (write-string (nh-record-text fragment) stream))))

(defun bulk-assertion-text (fact)
  ;; Returns the JSON string interior. Interpret its JSON escapes when needed.
  (bulk-read-fragments (concatenate 'string "fact:" (nh-assertion-id fact)) "text"
                       (nh-assertion-text-value fact) (nh-assertion-text-parts fact)))
