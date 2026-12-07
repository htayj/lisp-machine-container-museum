;;; Guest-side dispatch oracle for a disposable Open Genera Listener.
;;; LOAD this file after loading Statice Browser and Server. Run from the
;;; Listener with no pending typeahead. All returned CP commands are data.
(in-package "CL-USER")

(defvar *statice-input-trace* nil)
(defvar *statice-input-query* nil)

(defun statice-input-value (value)
  (cond ((and *statice-input-query* (eq value *statice-input-query*)) :fixture-query)
        ((stringp value) (substitute #\Space #\Newline value))
        ((consp value) (cons (statice-input-value (car value))
                             (statice-input-value (cdr value))))
        (t value)))

(defun statice-input-symbol (symbol)
  (if (symbolp symbol)
      (format nil "~A:~A" (package-name (symbol-package symbol)) (symbol-name symbol))
      :non-symbol))

(defun statice-input-key (char)
  (and (characterp char) (list (char-code char) (zl:char-bits char))))

(defun statice-input-lookup (original char &rest args)
  (multiple-value-bind (function owner)
      (apply original char args)
    (when *statice-input-trace*
      (push (list :lookup (statice-input-key char)
                  (and function (statice-input-symbol function))
                  (and owner (cp::command-table-name owner)))
            (cdr *statice-input-trace*)))
    (values function owner)))

(defun statice-input-argument (original kind char mode value)
  (multiple-value-bind (next-mode next-value)
      (funcall original kind char mode value)
    (when *statice-input-trace*
      (push (list :argument kind mode value next-mode next-value)
            (cdr *statice-input-trace*)))
    (values next-mode next-value)))

(defun statice-input-read (original &rest args)
  (let ((event (apply original args)))
    (when *statice-input-trace*
      (push (list :read (if (characterp event) (statice-input-key event) event))
            (cdr *statice-input-trace*)))
    event))

(defun statice-input-queue (stream events)
  (dolist (event events)
    (send stream :force-kbd-input event)))

(defun statice-input-consume (stream events continuation)
  (send stream :clear-input)
  (unwind-protect
      (progn
        (statice-input-queue stream events)
        (scl:condition-case (condition)
            (process:with-timeout (4 :error-p t)
              (multiple-value-list (funcall continuation)))
          (sys:abort '(:abort))
          (error (list :error (type-of condition) (format nil "~A" condition)))))
    (send stream :clear-input)))

(defun statice-input-line (out &rest record)
  (let ((*print-pretty* nil) (*print-length* nil) (*print-level* nil))
    (write (statice-input-value record) :stream out :escape t)
    (terpri out)))

(defun statice-input-case (out root label events &key unknown)
  (let* ((stream *terminal-io*)
         (*statice-input-trace* (list t))
         (result
           (statice-input-consume
             stream events
             (lambda ()
               (cp:read-accelerated-command
                 :stream stream :command-table root :timeout 30
                 :echo-accelerators nil
                 :abort-chars (list #\Abort)
                 :catch-accelerator-errors :abort :notification nil
                 :unknown-accelerator-is-command unknown
                 :unknown-accelerator-reader
                 (when (eq unknown :seed)
                   (lambda ()
                     (values :seed (statice-input-key (send stream :any-tyi)) :probe))))))))
    (statice-input-line out :case (cp::command-table-name root) label
                        (mapcar #'statice-input-key events)
                        (nreverse (cdr *statice-input-trace*))
                        result)
    (finish-output out)))

(defun statice-input-map (out root visit)
  (labels ((walk (map path owner)
             (when map
               (loop for i below (cp::kbd-accelerator-table-length map)
                     by (cp::kbd-accelerator-table-modulus)
                     for char = (cp::kbd-accelerator-table-character i map)
                     for handler = (cp::kbd-accelerator-table-function i map)
                     do (multiple-value-bind (prefix child)
                            (cp::prefix-accelerator-p handler)
                          (let ((keys (append path (list char))))
                            (statice-input-line out :map (cp::command-table-name root)
                                                owner (mapcar #'statice-input-key keys)
                                                (if prefix :prefix (statice-input-symbol handler)))
                            (if prefix (walk child keys owner)
                                (funcall visit keys handler))))))))
    (cp::map-over-command-table-inheritance
      root (lambda (owner)
             (let ((name (cp::command-table-name owner)))
               (statice-input-line out :table (cp::command-table-name root) name)
               (walk (cp::command-table-kbd-accelerator-table owner) nil name))))))

(defun statice-input-neighbors (out root entries)
  (dolist (original (remove-duplicates (mapcar #'caar entries) :key #'char-code))
    (dotimes (bits 16)
      (let ((char (zl:make-char original bits)))
        (multiple-value-bind (handler owner) (cp::lookup-accelerated-command char root)
          (statice-input-line out :neighbor (cp::command-table-name root)
                              (statice-input-key char)
                              (and handler (statice-input-symbol handler))
                              (and owner (cp::command-table-name owner))))))))

(defun statice-input-menus (out root)
  (let ((targets nil))
    (cp::map-over-command-table-inheritance
      root (lambda (owner)
             (dolist (handler (cp::command-table-menu-accelerator-table owner))
               (dolist (level (dw::command-menu-handler-menu-levels handler))
                 (pushnew (list level (dw::command-menu-handler-command-name handler))
                          targets :test #'equal)))))
    (dolist (target (reverse targets))
      (destructuring-bind (level name) target
        (dotimes (bits 32)
          (dotimes (button 3)
            (let* ((mouse-char (si:make-mouse-char button bits))
                   (gestures (dw::mouse-char-gestures mouse-char))
                   (handler (dw::command-menu-item-handler root level name (first gestures))))
              (statice-input-line out :menu (cp::command-table-name root)
                                  level name button bits gestures
                                  (and handler (statice-input-symbol (dw::command-menu-handler-function handler)))))))))))

(defun statice-input-registers (out)
  ;; Probe the typed CHARACTER parser using the real queue, saving/restoring
  ;; only ordinary printable ASCII register names on the Listener viewport.
  (let* ((stream *terminal-io*)
         (cp::*position-q-regs* (make-hash-table :test 'char-equal))
         (*standard-input* stream) (*query-io* stream)
         (*standard-output* stream))
    (dolist (char (append (loop for code from 32 to 126 collect (code-char code))
                           (loop for bits from 1 below 16 collect (zl:make-char #\A bits))))
      (clrhash cp::*position-q-regs*)
      (let* ((save (statice-input-consume stream (list char) #'cp::com-save-scroll-position))
                    (stored (gethash char cp::*position-q-regs*))
                    (restore (and stored
                                  (statice-input-consume stream (list char)
                                    #'cp::com-restore-scroll-position))))
               (statice-input-line out :register (statice-input-key char)
                                   (not (null stored)) save restore)))))

(defun statice-input-program (name)
  (cond ((string-equal name "ACCEPT-VALUES") (dw::make-program 'dw::accept-values))
        (t (send (dw::find-program-window
                   (if (string-equal name "STATICE-BROWSER")
                       'statice::statice-browser
                       (find-symbol "DBFS-OPERATIONS" "DARC")))
                 :program))))

(defun statice-input-extra (out root)
  (dolist (initial '(nil (#\c-minus) (#\m-2) (#\c-U)
                     (#\c-minus #\c-0) (#\c-minus #\c-2)
                     (#\c-m-2 #\c-U) (#\c-minus #\c-U)
                     (#\c-minus #\c-2 #\c-U)))
    (dolist (last (list #\c-minus #\m-2 #\c-U (zl:make-char (code-char 14) 3)))
      (statice-input-case out root :mixed (append initial (list last #\Scroll)))))
  (statice-input-case out root :disallowed (list #\c-2 #\m->))
  (statice-input-case out root :unbound (list #\Q))
  (statice-input-case out root :unbound (list #\s-n))
  (statice-input-case out root :seed (list #\Q) :unknown :seed)
  (statice-input-case out root :rubout (list #\Rubout #\Scroll) :unknown :seed)
  (statice-input-case out root :clear (list #\Clear-Input #\Scroll) :unknown :seed)
  (statice-input-case out root :scroll-fallback (list #\c-v #\Scroll) :unknown :seed))

(defun statice-input-dispatch (out root entries)
  (dolist (entry entries)
    (destructuring-bind (keys handler) entry
      (cond
        ((eq handler 'cp:read-full-command)
         (statice-input-case out root :full-command
           (append keys (coerce "Help" 'list) (list #\Return))))
        ((eq handler 'cp:yank-and-read-full-command)
         (statice-input-case out root :full-command (append keys (list #\Return))))
        ((member handler '(cp:sign-argument-command cp:digit-argument-command
                           cp:infinity-argument-command cp:control-u-argument-command))
         (statice-input-case out root :numeric (append keys (list #\Scroll))))
        (t (statice-input-case out root :direct keys)))))
  (statice-input-extra out root))

(defun verify-statice-input (path token &optional (suite :maps))
  (check-type suite (member :maps :dispatch :registers))
  (with-open-file (out path :direction :output :if-exists :error)
    (statice-input-line out :begin token suite)
    (let ((original-lookup (symbol-function 'cp::lookup-accelerated-command))
          (original-argument (symbol-function 'cp::process-argument))
          (original-read (symbol-function 'cp::read-accelerator-char)))
      (unwind-protect
          (progn
            (setf (symbol-function 'cp::lookup-accelerated-command)
                  (lambda (&rest args) (apply #'statice-input-lookup original-lookup args))
                  (symbol-function 'cp::process-argument)
                  (lambda (&rest args) (apply #'statice-input-argument original-argument args))
                  (symbol-function 'cp::read-accelerator-char)
                  (lambda (&rest args) (apply #'statice-input-read original-read args)))
            (if (eq suite :registers)
                (statice-input-registers out)
                (dolist (name '("STATICE-BROWSER" "ACCEPT-VALUES" "DBFS-Operations"))
                  (let ((root (cp:find-command-table name))
                        (entries nil))
                    (statice-input-map out root
                      (lambda (keys handler) (push (list keys handler) entries)))
                    (statice-input-menus out root)
                    (statice-input-neighbors out root entries)
                    (finish-output out)
                    (when (eq suite :dispatch)
                      (let ((dw::*program* (statice-input-program name)))
                        (if (string-equal name "ACCEPT-VALUES")
                            (scl:using-resource (form-stream dw::accept-values-stream *terminal-io*)
                              (let ((*statice-input-query*
                                      (scl:make-instance 'dw::accept-values-query
                                                         :stream form-stream
                                                         :presentation-type 'integer
                                                         :counter 0)))
                                (setf (dw::accept-values-stream dw::*program*) form-stream
                                      (scl:symbol-value-in-instance form-stream 'dw::cursor-query)
                                      *statice-input-query*)
                                (statice-input-dispatch out root (reverse entries))))
                            (statice-input-dispatch out root (reverse entries)))))))))
        (setf (symbol-function 'cp::lookup-accelerated-command) original-lookup
              (symbol-function 'cp::process-argument) original-argument
              (symbol-function 'cp::read-accelerator-char) original-read)))
    (statice-input-line out :end token suite)))
