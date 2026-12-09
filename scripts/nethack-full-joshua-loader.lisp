;;; -*- Mode: Joshua; Syntax: Joshua; Package: (nethack-full-joshua :use (joshua scl)); Base: 10; Lowercase: Yes -*-
;;;
;;; Full-corpus NetHack 5.0.0 (36,175 active assertions, 1,764 entities; 26 retracted filtered)
;;; native Symbolics Joshua 237 loader, readback counter, and red-mail/fire/cold query oracle.
;;;
;;; Design:
;;;   - Six typed native Joshua predicates using (no-variables-in-data-mixin default-predicate-model)
;;;     with (subject predicate value fact-id) argument order so Joshua's left-to-right
;;;     discrimination network hashes directly on subject and predicate while fact-id
;;;     at the leaf preserves per-assertion identity (including duplicate tuples).
;;;   - Explicit absence is a dedicated typed predicate (nh-absent-fact) distinct from
;;;     boolean NIL and empty string "".
;;;   - Backward-chaining rules derive armor-blocks-attack and suit-counters-dragon
;;;     on demand during ASK without triggering O(N^2) forward RETE joins during 36k TELLs.
;;;   - Functions are kept small to stay well below the Ivory 96-word stack frame limit.

(defpackage nethack-full-joshua
  (:nicknames "NHJF")
  (:use "JOSHUA" "SCL"))

(in-package "NETHACK-FULL-JOSHUA")

;;; 1. Typed base ontology predicates (native Joshua discrimination-net indexed).

(define-predicate nh-entity (entity kind label)
  (no-variables-in-data-mixin default-predicate-model))

(define-predicate nh-ref-fact (subject predicate target fact-id)
  (no-variables-in-data-mixin default-predicate-model))

(define-predicate nh-string-fact (subject predicate value fact-id)
  (no-variables-in-data-mixin default-predicate-model))

(define-predicate nh-integer-fact (subject predicate value fact-id)
  (no-variables-in-data-mixin default-predicate-model))

(define-predicate nh-boolean-fact (subject predicate value fact-id)
  (no-variables-in-data-mixin default-predicate-model))

(define-predicate nh-absent-fact (subject predicate fact-id)
  (no-variables-in-data-mixin default-predicate-model))

;;; 2. Demand-driven backward-chaining inference predicates & rules.

(define-predicate nh-armor-blocks-attack (item attack intrinsic)
  (no-variables-in-data-mixin default-predicate-model))

(define-predicate nh-suit-counters-dragon (armor dragon attack intrinsic)
  (no-variables-in-data-mixin default-predicate-model))

(defrule armor-blocks-attack-rule (:backward)
  IF [and [nh-ref-fact ?item grants-intrinsic ?intrinsic ?f1]
          [nh-ref-fact ?intrinsic blocks-attack ?attack ?f2]]
  THEN [nh-armor-blocks-attack ?item ?attack ?intrinsic])

(defrule suit-counters-dragon-rule (:backward)
  IF [and [nh-ref-fact ?armor equips-in-slot slot-suit ?f1]
          [nh-armor-blocks-attack ?armor ?attack ?intrinsic]
          [nh-ref-fact ?dragon supertype class-dragon ?f2]
          [nh-ref-fact ?dragon deals-attack ?attack ?f3]]
  THEN [nh-suit-counters-dragon ?armor ?dragon ?attack ?intrinsic])

;;; 3. Manifest state & streaming native Joshua TELL loader.

(defvar *loaded-manifest* nil)

(defun tell-nh-row (form)
  (let ((tag (first form)))
    (ecase tag
      (:manifest
        (setq *loaded-manifest* (rest form))
        :manifest)
      (:e
        (tell (make-predication
                (list 'nh-entity (second form) (third form) (fourth form))))
        :e)
      (:r
        (tell (make-predication
                (list 'nh-ref-fact (second form) (third form) (fourth form) (fifth form))))
        :r)
      (:s
        (tell (make-predication
                (list 'nh-string-fact (second form) (third form) (fourth form) (fifth form))))
        :s)
      (:i
        (tell (make-predication
                (list 'nh-integer-fact (second form) (third form) (fourth form) (fifth form))))
        :i)
      (:b
        (tell (make-predication
                (list 'nh-boolean-fact (second form) (third form) (fourth form) (fifth form))))
        :b)
      (:a
        (tell (make-predication
                (list 'nh-absent-fact (second form) (third form) (fourth form))))
        :a))))

(defun load-nethack-full-kb (data-pathname &key (clear-database t) (progress-every 5000))
  (when clear-database
    (clear t nil))
  (setq *loaded-manifest* nil)
  (let ((n-entities 0)
        (n-ref 0)
        (n-string 0)
        (n-integer 0)
        (n-boolean 0)
        (n-absent 0)
        (total-facts 0)
        (start-time (get-internal-real-time))
        (*package* (find-package "NETHACK-FULL-JOSHUA"))
        (*read-eval* nil))
    (with-open-file (in data-pathname :direction :input)
      (loop for form = (read in nil :eof)
            until (eq form :eof) do
        (let ((tag (tell-nh-row form)))
          (case tag
            (:e (incf n-entities))
            (:r (incf n-ref) (incf total-facts))
            (:s (incf n-string) (incf total-facts))
            (:i (incf n-integer) (incf total-facts))
            (:b (incf n-boolean) (incf total-facts))
            (:a (incf n-absent) (incf total-facts)))
          (when (and progress-every
                     (plusp progress-every)
                     (member tag '(:r :s :i :b :a) :test #'eq)
                     (zerop (mod total-facts progress-every)))
            (format t "~&[nhjf] told ~D active facts (~D ent, ~D ref, ~D str, ~D int, ~D bool, ~D abs)~%"
                    total-facts n-entities n-ref n-string n-integer n-boolean n-absent)
            (finish-output)))))
    (let ((elapsed-sec (/ (float (- (get-internal-real-time) start-time))
                          (float internal-time-units-per-second))))
      (format t "~&[nhjf] LOAD DONE in ~,2F s: ~D entities, ~D active facts.~%"
              elapsed-sec n-entities total-facts)
      (finish-output)
      (list :entities n-entities
            :active-facts total-facts
            :ref n-ref
            :string n-string
            :integer n-integer
            :boolean n-boolean
            :absent n-absent
            :elapsed-seconds elapsed-sec))))

;;; 4. Native Joshua ASK readback counters & red-mail/fire/cold queries.

(defun sort-symbols (syms)
  (sort (copy-list syms) #'string-lessp :key #'symbol-name))

(defun sort-tuples (tuples)
  (sort (copy-list tuples)
        #'(lambda (a b)
            (string-lessp (format nil "~S" a) (format nil "~S" b)))))

(defun query-entity-refs (subj)
  (let ((acc nil))
    (ask `[nh-ref-fact ,subj ?pred ?target ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (push (list ?pred ?target ?id) acc))
         :do-backward-rules nil :do-questions nil)
    (sort-tuples acc)))

(defun query-entity-ints (subj)
  (let ((acc nil))
    (ask `[nh-integer-fact ,subj ?pred ?val ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (push (list ?pred ?val ?id) acc))
         :do-backward-rules nil :do-questions nil)
    (sort-tuples acc)))

(defun query-entity-bools (subj)
  (let ((acc nil))
    (ask `[nh-boolean-fact ,subj ?pred ?val ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (push (list ?pred ?val ?id) acc))
         :do-backward-rules nil :do-questions nil)
    (sort-tuples acc)))

(defun query-items-granting (intrinsic)
  (let ((acc nil))
    (ask `[nh-ref-fact ?item grants-intrinsic ,intrinsic ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (pushnew ?item acc :test #'eq))
         :do-backward-rules nil :do-questions nil)
    (sort-symbols acc)))

(defun query-blocks-attack (intrinsic)
  (let ((acc nil))
    (ask `[nh-ref-fact ,intrinsic blocks-attack ?attack ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (pushnew ?attack acc :test #'eq))
         :do-backward-rules nil :do-questions nil)
    (sort-symbols acc)))

(defun query-resistant-monsters-count (intrinsic)
  (let ((n 0))
    (ask `[nh-ref-fact ?mon resistant-to ,intrinsic ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (incf n))
         :do-backward-rules nil :do-questions nil)
    n))

(defun query-armor-blocks (item)
  (let ((acc nil))
    (ask `[nh-armor-blocks-attack ,item ?attack ?intrinsic]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (pushnew (list ?attack ?intrinsic) acc :test #'equal))
         :do-backward-rules t :do-questions nil)
    (sort-tuples acc)))

(defun query-suit-counters-for-armor (armor)
  (let ((acc nil))
    (ask `[nh-suit-counters-dragon ,armor ?dragon ?attack ?intrinsic]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (pushnew (list ?dragon ?attack ?intrinsic) acc :test #'equal))
         :do-backward-rules t :do-questions nil)
    (sort-tuples acc)))

(defun query-suits-countering-dragon (dragon)
  (let ((acc nil))
    (ask `[nh-suit-counters-dragon ?armor ,dragon ?attack ?intrinsic]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (pushnew (list ?armor ?attack ?intrinsic) acc :test #'equal))
         :do-backward-rules t :do-questions nil)
    (sort-tuples acc)))

(defun count-entities-kb ()
  (let ((n 0))
    (ask [nh-entity ?e ?k ?l]
         #'(lambda (deriv) (declare (ignore deriv)) (incf n))
         :do-backward-rules nil :do-questions nil)
    n))

(defun count-ref-facts-kb (fact-ids retracted-set)
  (let ((n 0) (hits nil))
    (ask [nh-ref-fact ?s ?p ?t ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (incf n)
             (setf (gethash ?id fact-ids) t)
             (when (gethash ?id retracted-set) (push ?id hits)))
         :do-backward-rules nil :do-questions nil)
    (values n hits)))

(defun count-string-facts-kb (fact-ids retracted-set)
  (let ((n 0) (hits nil))
    (ask [nh-string-fact ?s ?p ?v ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (incf n)
             (setf (gethash ?id fact-ids) t)
             (when (gethash ?id retracted-set) (push ?id hits)))
         :do-backward-rules nil :do-questions nil)
    (values n hits)))

(defun count-integer-facts-kb (fact-ids retracted-set)
  (let ((n 0) (hits nil))
    (ask [nh-integer-fact ?s ?p ?v ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (incf n)
             (setf (gethash ?id fact-ids) t)
             (when (gethash ?id retracted-set) (push ?id hits)))
         :do-backward-rules nil :do-questions nil)
    (values n hits)))

(defun count-boolean-facts-kb (fact-ids retracted-set)
  (let ((n 0) (bt 0) (bf 0) (hits nil))
    (ask [nh-boolean-fact ?s ?p ?v ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (incf n)
             (if ?v (incf bt) (incf bf))
             (setf (gethash ?id fact-ids) t)
             (when (gethash ?id retracted-set) (push ?id hits)))
         :do-backward-rules nil :do-questions nil)
    (values n bt bf hits)))

(defun count-absent-facts-kb (fact-ids retracted-set)
  (let ((n 0) (hits nil))
    (ask [nh-absent-fact ?s ?p ?id]
         #'(lambda (deriv)
             (declare (ignore deriv))
             (incf n)
             (setf (gethash ?id fact-ids) t)
             (when (gethash ?id retracted-set) (push ?id hits)))
         :do-backward-rules nil :do-questions nil)
    (values n hits)))

(defun collect-counts-kb ()
  (let ((fact-ids (make-hash-table :test #'equal))
        (retracted-set (make-hash-table :test #'equal))
        (ent-count (count-entities-kb))
        (retracted-hits nil))
    (dolist (rid (getf *loaded-manifest* :retracted-ids))
      (setf (gethash rid retracted-set) t))
    (multiple-value-bind (ref-count h1) (count-ref-facts-kb fact-ids retracted-set)
      (multiple-value-bind (str-count h2) (count-string-facts-kb fact-ids retracted-set)
        (multiple-value-bind (int-count h3) (count-integer-facts-kb fact-ids retracted-set)
          (multiple-value-bind (bool-count bt bf h4) (count-boolean-facts-kb fact-ids retracted-set)
            (multiple-value-bind (abs-count h5) (count-absent-facts-kb fact-ids retracted-set)
              (setq retracted-hits (append h1 h2 h3 h4 h5))
              (values
                (list :entities ent-count
                      :active-facts (+ ref-count str-count int-count bool-count abs-count)
                      :unique-fact-ids (hash-table-count fact-ids)
                      :ref ref-count
                      :string str-count
                      :integer int-count
                      :boolean bool-count
                      :boolean-true bt
                      :boolean-false bf
                      :absent abs-count)
                retracted-hits))))))))

(defun collect-queries-kb ()
  (list :red-mail-refs (query-entity-refs 'red-dragon-scale-mail)
        :red-mail-ints (query-entity-ints 'red-dragon-scale-mail)
        :red-mail-bools (query-entity-bools 'red-dragon-scale-mail)
        :red-mail-armor-blocks (query-armor-blocks 'red-dragon-scale-mail)
        :red-mail-suit-counters (query-suit-counters-for-armor 'red-dragon-scale-mail)
        :fire-resistance-blocks (query-blocks-attack 'fire-resistance)
        :cold-resistance-blocks (query-blocks-attack 'cold-resistance)
        :fire-resistance-grantors (query-items-granting 'fire-resistance)
        :cold-resistance-grantors (query-items-granting 'cold-resistance)
        :fire-resistant-monster-count (query-resistant-monsters-count 'fire-resistance)
        :cold-resistant-monster-count (query-resistant-monsters-count 'cold-resistance)
        :silver-dragon-suit-counters (query-suits-countering-dragon 'silver-dragon)))

(defun counts-match-manifest-p (counts retracted-hits queries)
  (and (eql (getf counts :entities) (getf *loaded-manifest* :entities))
       (eql (getf counts :active-facts) (getf *loaded-manifest* :active-facts))
       (eql (getf counts :unique-fact-ids) (getf *loaded-manifest* :active-facts))
       (eql (getf counts :ref) (getf *loaded-manifest* :ref))
       (eql (getf counts :string) (getf *loaded-manifest* :string))
       (eql (getf counts :integer) (getf *loaded-manifest* :integer))
       (eql (getf counts :boolean) (getf *loaded-manifest* :boolean))
       (eql (getf counts :absent) (getf *loaded-manifest* :absent))
       (null retracted-hits)
       (member '(attack-fire fire-resistance) (getf queries :red-mail-armor-blocks) :test #'equal)
       (member '(red-dragon attack-fire fire-resistance) (getf queries :red-mail-suit-counters) :test #'equal)
       (member 'attack-fire (getf queries :fire-resistance-blocks) :test #'eq)
       (member 'attack-cold (getf queries :cold-resistance-blocks) :test #'eq)
       (member 'red-dragon-scale-mail (getf queries :fire-resistance-grantors) :test #'eq)
       (plusp (length (getf queries :cold-resistance-grantors)))
       (plusp (length (getf queries :silver-dragon-suit-counters)))))

(defun verify-nethack-full-kb (&optional report-pathname)
  (let ((start-time (get-internal-real-time)))
    (multiple-value-bind (counts retracted-hits) (collect-counts-kb)
      (let* ((queries (collect-queries-kb))
             (all-ok (counts-match-manifest-p counts retracted-hits queries))
             (elapsed-sec (/ (float (- (get-internal-real-time) start-time))
                             (float internal-time-units-per-second)))
             (report
               (list :status (if all-ok :pass :fail)
                     :elapsed-verify-seconds elapsed-sec
                     :manifest-cluster (getf *loaded-manifest* :cluster)
                     :manifest-version (getf *loaded-manifest* :version)
                     :manifest-retracted-filtered (getf *loaded-manifest* :retracted-filtered)
                     :retracted-hits retracted-hits
                     :counts counts
                     :queries queries)))
        (when report-pathname
          (with-open-file (out report-pathname :direction :output :if-exists :new-version)
            (let ((*print-pretty* t) (*print-length* nil) (*print-level* nil))
              (prin1 report out)
              (terpri out))))
        (format t "~&[nhjf] VERIFY ~A in ~,2F s: entities=~D active=~D unique-ids=~D retracted-hits=~D~%"
                (getf report :status) elapsed-sec
                (getf counts :entities) (getf counts :active-facts)
                (getf counts :unique-fact-ids) (length retracted-hits))
        (finish-output)
        report))))
