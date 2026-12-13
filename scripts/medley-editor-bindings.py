#!/usr/bin/env python3
"""Read live SEdit/TEdit dispatch tables in one private Medley computer-use session."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
SESSIONS = ROOT / "build/medley-computer-use"
PROBE = "museum-editor-bindings.lisp"
OUTPUT = "museum-editor-bindings.tsv"
EVALUATE = f'(with-open-file (s "{{UNIX}}/state/{PROBE}") (eval (read s)))'
EXPECTED_LAUNCH = {
    "source_kind": "full",
    "release": "medley-261130-635f9f8f_260319-9259716e",
    "source_sysout_sha256": "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b",
    "maiko_sha256": "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc",
    "greet_sha256": "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034",
    "archive_sha256": "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1",
}

# Treat exported command identifiers as printed data only. Never evaluate guest
# output on the host. Do not invoke any enumerated command.
GUEST = r'''(progn
(load "{MEDLEY}<sources>SEDIT-DECLS.LCOM")

(defun museum-editor-binding-row (stream kind code name value)
  (let ((*package* (find-package "KEYWORD")) (*print-base* 10)
        (*print-radix* nil) (*print-pretty* nil) (*print-level* nil)
        (*print-length* nil))
    (format stream "~A~C~A~C~A~C~S~%" kind #\Tab code #\Tab name #\Tab value)))

(let* ((context (sedit::sedit (list 'museum-scratch "text" (list 17 23))
                            (list :name 'museum-scratch :region
                                  (il:createregion 585 470 510 230))
                            '(:dontwait)))
       (win (il:createw (il:createregion 585 115 510 245) "Museum TEdit Scratch"))
       (text (il:textstream (il:tedit nil win nil '(il:leavetty t))))
       (profile (il:fetch (sedit::edit-context sedit::profile) il:of context))
       (env (il:fetch (sedit::edit-context sedit::environment) il:of context))
       (commands (il:fetch (sedit::edit-env sedit::command-table) il:of env))
       (rt (il:textprop text 'il:readtable))
       (limit 65535))
  (unless (and (il:charcodep limit) (not (il:charcodep (1+ limit))))
    (error "Unexpected editor charcode domain"))
  (with-open-file (out "{UNIX}/state/museum-editor-bindings.tsv"
                       :direction :output :if-exists :error)
    (museum-editor-binding-row out "schema" 1 "charcodes" limit)
    (maphash #'(lambda (key command)
               (museum-editor-binding-row out
                 (if (integerp key) "sedit-direct" "sedit-symbol")
                 (if (integerp key) key "-")
                 (if (integerp key) (il:charcode.encode key) (symbol-name key))
                 command)) commands)
    (museum-editor-binding-row out "sedit-meta" "-" "hash-count"
                              (hash-table-count commands))
    (xcl::with-profile profile
      (loop for code from 0 to limit
            for syntax = (il:getsyntax code)
            for direct = (gethash code commands)
            for syntax-leaf = (gethash syntax commands)
            when (and syntax-leaf (not direct))
            do (museum-editor-binding-row out "sedit-syntax" code
                   (il:charcode.encode code) syntax-leaf)))
    (let ((names (il:tedit.get.all.charactions rt t)))
      (museum-editor-binding-row out "tedit-meta" "-" "named-count" (length names))
      (loop for code from 0 to limit
            for impl = (il:tedit.getfunction code rt)
            when impl
            do (museum-editor-binding-row out "tedit-function" code
                  (il:charcode.encode code) (list (cdr (assoc code names)) impl))))
    (museum-editor-binding-row out "end" 1 "complete" limit))))
'''


# Separate fixture: native TEdit prompt and guarded-finish functions. Only the
# synthetic scratch document is dirty; the probe has no Put or save path.
PROMPT_GUEST = r'''(progn
(defvar *museum-prompt-window* nil)
(defvar *museum-prompt-text* nil)

(defun museum-prompt-log (case phase value)
  (with-open-file (s (format nil "{UNIX}/state/~A-~A.sexp" case phase)
                     :direction :output :if-exists :error)
    (let* ((w *museum-prompt-window*) (text *museum-prompt-text*)
           (tty (il:tty.process)) (prompt (il:getpromptwindow w)))
      (format s "~S~%" (list (if (stringp value) (il:chcon value) value)
        (and tty (eq tty (il:windowprop w 'il:process)))
        (and tty (eq tty (il:windowprop prompt 'il:process)))
        (il:textprop text 'il:copyonly) (il:textprop text 'il:readonly)
        (il:tedit.streamchangedp text)
        (il:coercetextstream (il:copytextstream text) 'il:string)
        (not (null (il:openwp w))))))))

(defun museum-prompt-monitor (case)
  (do () ((and (il:textprop *museum-prompt-text* 'il:copyonly)
               (il:tty.process)
               (eq (il:tty.process) (il:windowprop
                   (il:getpromptwindow *museum-prompt-window*) 'il:process))))
    (il:dismiss 20))
  (museum-prompt-log case "during" nil))

(defun museum-prompt-case (case delimiters)
  (il:add.process (list 'museum-prompt-monitor case))
  (let ((value (il:tedit.getinput *museum-prompt-text* case nil delimiters)))
    (museum-prompt-log case "after" value)))

(defun museum-prompt-sequence ()
  (museum-prompt-log "fixture" "ready"
    (if (boundp 'il::ttyin.use.exact.chars) il::ttyin.use.exact.chars :unbound))
  (museum-prompt-case "default-tab" nil)
  (museum-prompt-case "default-escape" nil)
  (museum-prompt-case "default-ctrl-x" nil)
  (museum-prompt-case "custom-semicolon" (list 59))
  (museum-prompt-log "quit-right" "waiting" nil)
  (museum-prompt-log "quit-right" "after"
      (il::|\\TEDIT.FINISHEDIT?| *museum-prompt-text*))
  (museum-prompt-log "quit-left" "waiting" nil)
  (let ((value (il::|\\TEDIT.FINISHEDIT?| *museum-prompt-text*)))
    (il:dismiss 300)
    (museum-prompt-log "quit-left" "after" value)))

(setq *museum-prompt-window* (il:createw (il:createregion 585 115 510 245)
                                        "Museum Prompt Scratch"))
(setq *museum-prompt-text* (il:textstream (il:tedit nil *museum-prompt-window*)))
(il:tedit.insert *museum-prompt-text* "prompt body" 1)
(il:add.process '(museum-prompt-sequence)))
'''


ABORT_GUEST = r'''(progn
(load "{MEDLEY}<sources>SEDIT-DECLS.LCOM")

(defvar *museum-abort-context* nil)
(defvar *museum-abort-original-confirm* (symbol-function 'il::mouseconfirm))
(defvar *museum-abort-count* 0)

(defun museum-abort-state (phase decision)
  (let* ((context *museum-abort-context*)
         (root (il:fetch (sedit::edit-context sedit::root) il:of context))
         (node (cadr (il:fetch (sedit::edit-node sedit::sub-nodes) il:of root))))
    (with-open-file (s (format nil "{UNIX}/state/sedit-confirm-~D-~A.sexp"
                          *museum-abort-count* phase) :direction :output :if-exists :error)
      (format s "~S~%" (list decision
        (il:fetch (sedit::edit-node sedit::structure) il:of node)
        (not (null (il:fetch (sedit::edit-context sedit::undo-list) il:of context)))
        (il:fetch (sedit::edit-context sedit::changed-structure?) il:of context))))))

(defun museum-abort-confirm (&rest args)
  (if (and *museum-abort-context* (stringp (car args))
           (search "ABORT ALL changes" (car args)))
      (progn
        (incf *museum-abort-count*)
        (museum-abort-state "before" :waiting)
        (let ((value (apply *museum-abort-original-confirm* args)))
          (museum-abort-state "after" (not (null value)))
          (when (= *museum-abort-count* 2)
            (setf (symbol-function 'il::mouseconfirm) *museum-abort-original-confirm*))
          value))
      (apply *museum-abort-original-confirm* args)))

(defun museum-abort-completion (context structure state)
  (with-open-file (s "{UNIX}/state/sedit-completion.sexp"
                     :direction :output :if-exists :error)
    (format s "~S~%" (list state structure
       (not (null (il:fetch (sedit::edit-context sedit::undo-list) il:of context)))
       (il:fetch (sedit::edit-context sedit::changed-structure?) il:of context)))))

(setq *museum-abort-context*
      (sedit::sedit (list 17 23)
          (list :name 'museum-abort :region (il:createregion 585 470 510 230)
                :select-structure 17 :completion-fn 'museum-abort-completion)
          '(:dontwait)))
(setf (symbol-function 'il::mouseconfirm) #'museum-abort-confirm)
(with-open-file (s "{UNIX}/state/abort-ready.sexp" :direction :output :if-exists :error)
  (format s "~S~%" :ready)))
'''


# Replay in two fresh scratch contexts. The SEdit environment is copied and all
# original command leaves are replaced by log-only handlers except the bounded
# escape micro-test. The TEdit copy retains its syntax classes, with function
# entries replaced by one log-only handler. Neither uses destructive commands.
REPLAY_GUEST = r'''(progn
(load "{MEDLEY}<sources>SEDIT-DECLS.LCOM")

(defvar *museum-replay-phase* nil)
(defvar *museum-replay-index* -1)
(defvar *museum-replay-defaults* 0)
(defvar *museum-replay-done* nil)
(defvar *museum-replay-out* nil)
(defvar *museum-replay-table* nil)
(defvar *museum-replay-getkey* nil)
(defvar *museum-replay-update* nil)
(defvar *museum-tedit-current* nil)
(defvar *museum-tedit-hits* 0)

(defun museum-replay-p (context)
  (eq (il:fetch (sedit::edit-context sedit::icon-title) il:of context)
      'museum-replay-sedit))

(defun museum-replay-row (kind index key)
  (format *museum-replay-out* "~A~C~D~C~A~%" kind #\Tab index #\Tab key))

(defun museum-sedit-key (context)
  (if (not (museum-replay-p context))
      (funcall *museum-replay-getkey* context)
      (let ((n (incf *museum-replay-index*)))
        (when (zerop (mod n 128)) (il:dismiss 1))
        (cond
          ((< n 65536) n)
          ((= n 65536)
           (setq *museum-replay-phase* :shadow)
           (setf (gethash 40 *museum-replay-table*)
                 '(museum-sedit-hit nil "shadow" 40))
           40)
          ((= n 65537)
           (remhash 40 *museum-replay-table*)
           (setf (gethash 'il:escape *museum-replay-table*)
                 '(sedit::input-escape nil))
           (setq *museum-replay-phase* :first-escape)
           92)
          ((= n 65538) 40)
          ((= n 65539)
           (setq *museum-replay-phase* :second-escape)
           92)
          ((= n 65540) '(museum-sedit-hit nil "queued" :external))
          ((= n 65541) 40)
          (t (museum-replay-row "sedit-defaults" 65536 *museum-replay-defaults*)
             (setq *museum-replay-done* t)
             (funcall *museum-replay-getkey* context))))))

(defun museum-sedit-update (context &rest args)
  (unless (museum-replay-p context)
    (apply *museum-replay-update* context args)))

(defun museum-sedit-hit (context code kind key)
  (declare (ignore context))
  (if *museum-replay-phase*
      (museum-replay-row kind *museum-replay-index* key)
      (museum-replay-row kind code key))
  (not (equal kind "shadow")))

(defun museum-sedit-default (context code)
  (declare (ignore context))
  (if *museum-replay-phase*
      (museum-replay-row "default" *museum-replay-index* code)
      (incf *museum-replay-defaults*)))

(defun museum-tedit-hit (text object selection)
  (declare (ignore text object selection))
  (incf *museum-tedit-hits*)
  (museum-replay-row "tedit" *museum-tedit-current* "handled")
  nil)

(defun museum-tedit-replay ()
  (let* ((w (il:createw (il:createregion 585 115 510 245) "Museum TEdit Replay"))
         (text (il:textstream (il:tedit nil w nil '(il:leavetty t))))
         (original (il:textprop text 'il:readtable))
         (rt (il:copyreadtable original))
         (unbound 0))
    (when (eq original rt) (error "TEdit readtable did not copy"))
    (il:textprop text 'il:readtable rt)
    (dotimes (n 65536)
      (when (il:tedit.getfunction n rt)
        (il:tedit.setfunction n 'museum-tedit-hit rt)))
    (dotimes (n 65536)
      (let ((impl (il:tedit.getfunction n rt))
            (before *museum-tedit-hits*))
        (unless (or (null impl) (eq impl 'museum-tedit-hit))
          (error "Non-neutralized TEdit binding: ~S" n))
        (setq *museum-tedit-current* n)
        (let ((handled (il::|\\TEDIT.COMMAND.FUNCTION?| text n)))
          (if impl
              (unless (and handled (= *museum-tedit-hits* (1+ before)))
                (error "TEdit sentinel not privately handled: ~S" n))
              (progn
                (when (or handled (/= *museum-tedit-hits* before))
                  (error "Unbound TEdit code incorrectly handled: ~S" n))
                (incf unbound))))))
    (museum-replay-row "tedit-unbound" 65536 unbound)
    (il:textprop text 'il:readtable original)))

(defun museum-sedit-replay ()
  (let* ((original sedit::lisp-edit-environment)
         (table (il:fetch (sedit::edit-env sedit::command-table) il:of original))
         (copy (make-hash-table :size (hash-table-count table)))
         (environment (il:create sedit::edit-env il:using original
                        sedit::command-table il:_ copy
                        sedit::default-char-handler il:_ 'museum-sedit-default)))
    (setq *museum-replay-table* copy
          *museum-replay-getkey* (symbol-function 'sedit::getkey)
          *museum-replay-update* (symbol-function 'sedit::update))
    (maphash #'(lambda (key value)
                (declare (ignore value))
                (setf (gethash key copy) (list 'museum-sedit-hit nil
                   (if (integerp key) "direct" "syntax") key))) table)
    (unwind-protect
        (progn
          (setf (symbol-function 'sedit::getkey) #'museum-sedit-key)
          (setf (symbol-function 'sedit::update) #'museum-sedit-update)
          (sedit::sedit (list 17 23)
            (list :name 'museum-replay-sedit :environment environment
                  :region (il:createregion 585 470 510 230)) '(:dontwait))
          (do () (*museum-replay-done*) (il:dismiss 20)))
      (setf (symbol-function 'sedit::getkey) *museum-replay-getkey*)
      (setf (symbol-function 'sedit::update) *museum-replay-update*))))

(with-open-file (s "{UNIX}/state/editor-replay.tsv" :direction :output :if-exists :error)
  (setq *museum-replay-out* s)
  (museum-tedit-replay)
  (museum-sedit-replay)
  (museum-replay-row "end" 65536 "complete")))
'''


# Read the real native menu records, including recursively declared popup
# items. TEdit persistent controls are image objects in menu text streams,
# not native MENU records; read their control descriptors without invoking them.
MENU_GUEST = r'''(progn
(load "{MEDLEY}<sources>SEDIT-DECLS.LCOM")

(defvar *museum-editor-help* nil)
(defvar *museum-editor-menu-out* nil)
(defvar *museum-menu-text* nil)
(defvar *museum-menu-original-dispatch* (symbol-function 'il::|\\TEDIT.COMMAND.FUNCTION?|))
(defvar *museum-menu-button-count* 0)

(defun museum-menu-button-dispatch (text code)
  (if (and (eq text *museum-menu-text*) (member code '(578 610)))
      (progn
        (incf *museum-menu-button-count*)
        (with-open-file (s (format nil "{UNIX}/state/editor-button-~D.sexp" *museum-menu-button-count*)
                           :direction :output :if-exists :error)
           (format s "~D~%" code))
        (when (= *museum-menu-button-count* 2)
          (setf (symbol-function 'il::|\\TEDIT.COMMAND.FUNCTION?|) *museum-menu-original-dispatch*))
        t)
      (funcall *museum-menu-original-dispatch* text code)))

(defun museum-menu-inert (value)
  (cond ((or (symbolp value) (numberp value) (stringp value)) value)
        ((and (consp value) (member (car value) '(lambda il:lambda))) :lambda)
        ((consp value) (cons (museum-menu-inert (car value)) (museum-menu-inert (cdr value))))
        ((functionp value) :function)
        (t :object)))

(defun museum-menu-row (family path &rest data)
  (let ((*package* (find-package "INTERLISP")) (*print-base* 10)
        (*print-radix* nil) (*print-pretty* nil) (*print-level* nil) (*print-length* nil))
    (format *museum-editor-menu-out* "~A~C~A~C~S~%" family #\Tab path #\Tab
            (museum-menu-inert data))))

(defun museum-menu-walk (name menu items parent)
  (loop for item in items for n from 1
        for path = (format nil "~A~D" parent n)
        for sub = (il::|\\MENUSUBITEMS| menu item)
        do (museum-menu-row name path (il::|\\MENUITEMLABEL| item)
                (if (and (consp item) (consp (cdr item))) (cadr item) item)
                (cond ((eq (car sub) 'il::popup) :popup) (sub :arrow)))
           (when sub (museum-menu-walk name menu
                       (if (eq (car sub) 'il::popup) (cdr sub) sub)
                       (concatenate 'string path ".")))))

(defun museum-native-menu (name menu)
  (when (il:fetch (il::menu il::subitemfn) il:of menu)
    (error "Not running arbitrary submenu provider for ~A" name))
  (museum-menu-row name 0 (il:fetch (il::menu il::whenselectedfn) il:of menu))
  (museum-menu-walk name menu (il:fetch (il::menu il::items) il:of menu) ""))

(defun museum-read-help (menu &rest args)
  (declare (ignore args))
  (setq *museum-editor-help* menu)
  nil)

(defun museum-sedit-menu-records ()
  (let* ((context (sedit::sedit (list 17 23) (list :name 'museum-menu-sedit :region
                   (il:createregion 585 470 510 210)) '(:dontwait)))
         (original (symbol-function 'il::menu))
         (attached (sedit::get-menu context)))
    (unwind-protect
        (progn (setf (symbol-function 'il::menu) #'museum-read-help)
               (sedit::helpmenu context))
      (setf (symbol-function 'il::menu) original))
    (museum-native-menu "sedit-help" *museum-editor-help*)
    (loop for item in (il:windowprop attached 'il::fm.items) for n from 1
          do (apply #'museum-menu-row "sedit-attached" n
                    (mapcar #'(lambda (p) (il:fm.itemprop item p))
                        '(il::id il::type il::label il::selectedfn il::links))))))

(defun museum-tedit-control (name path obj)
  (apply #'museum-menu-row name path
         (mapcar #'(lambda (p) (il:imageobjprop obj p))
                 '(il::identifier il::label il::fieldtype il::selectfn il::statefn
                   il::statechangefn il::state il::ignore)))
  (loop for child in (il:imageobjprop obj 'il::subobjects) for n from 1
        do (museum-tedit-control name (format nil "~A.~D" path n) child)))

(defun museum-tedit-controls (name stream)
  (loop for position from 1
        for obj = (il::|\\TEDIT.NTHCHARCODE| stream position)
        while obj
        when (il:imageobjp obj)
        do (museum-tedit-control name position obj)))

(defun museum-tedit-menu-records ()
  (let* ((w (il:createw (il:createregion 585 115 510 245) "Museum TEdit Menu Fixture"))
         (text (il:textstream (il:tedit nil w nil '(il:leavetty t)))))
    (setq *museum-menu-text* text)
    (museum-menu-row "tedit-title" -1 (il:windowprop w 'il::tedit.titlemenufn)
        (not (null (il:windowprop w 'il::tedit.menu)))
        (not (null (il:windowprop w 'il::tedit.menu.commands))))
    (museum-native-menu "tedit-title" il::tedit.default.menu)
    (museum-tedit-controls "tedit-expanded" (il::|\\TEDIT.EXPANDEDMENU.CREATE|))
    (museum-tedit-controls "tedit-character" (il::|\\TEDIT.CHARMENU.CREATE| text))
    (museum-tedit-controls "tedit-paragraph" (il::|\\TEDIT.PARAMENU.CREATE|))
    (museum-tedit-controls "tedit-page" (il::|\\TEDIT.PAGEMENU.CREATE| text))
    (il::tedit.buttons.build)
    (let ((menu (car (il:windowprop il::tedit.buttons.window 'il::menu))))
      (museum-native-menu "tedit-buttons" menu))))

(with-open-file (s "{UNIX}/state/editor-menus.tsv" :direction :output :if-exists :error)
  (setq *museum-editor-menu-out* s)
  (museum-sedit-menu-records)
  (museum-tedit-menu-records)
  (museum-menu-row "end" 0 :complete))
(setf (symbol-function 'il::|\\TEDIT.COMMAND.FUNCTION?|) #'museum-menu-button-dispatch))
'''


# Stock-handler witnesses. Instrument only scratch extension points and read
# native state; do not substitute body commands, menus, prompts or compiler.
STOCK_COMMON = r'''
(defun museum-stock-record (name value)
  (let ((*package* (find-package "INTERLISP")) (*print-base* 10)
        (*print-pretty* nil) (*print-level* nil) (*print-length* nil))
    (with-open-file (out (format nil "{UNIX}/state/stock-~A.sexp" name)
                         :direction :output :if-exists :error)
      (format out "~S~%" value))))
'''

STOCK_SEDIT_GUEST = '(progn\n' + STOCK_COMMON + r'''
(load "{MEDLEY}<sources>SEDIT-DECLS.LCOM")
(defvar *museum-stock-context* nil)
(defvar *museum-stock-compiler* sedit::*compile-fn*)
(defvar *museum-stock-attempt* 0)
(defvar *museum-stock-completions* 0)

(defun museum-stock-function (x) (+ x 17))

(defun museum-stock-sedit-state (context)
  (let ((w (il:fetch (sedit::edit-context sedit::display-window) il:of context)))
    (list (il:fetch (sedit::edit-context sedit::changed-structure?) il:of context)
          (not (null (il:fetch (sedit::edit-context sedit::undo-list) il:of context)))
          (not (null (il:openwp w)))
          (eq (il:tty.process) (il:windowprop w 'il:process))
          (compiled-function-p (symbol-function 'museum-stock-function))
          (museum-stock-function 8))))

(defun museum-stock-completion (ctx body changed)
  (sedit::completion ctx body changed 'museum-stock-function 'il:fns nil)
  (museum-stock-record (format nil "completion-~D" (incf *museum-stock-completions*))
    (list changed (car (last body)) (museum-stock-sedit-state ctx))))

(defun museum-stock-compile (name type body)
  (if (not (eq name 'museum-stock-function))
      (funcall *museum-stock-compiler* name type body)
      (let ((n (incf *museum-stock-attempt*)) (returned nil))
        (museum-stock-record (format nil "compile-before-~D" n)
          (list type (car (last body)) (museum-stock-sedit-state *museum-stock-context*)))
        (unwind-protect
            (multiple-value-prog1
                ;; Give the stock compiler a malformed lambda list on the
                ;; first attempt, independent of the installed edit.
                (funcall *museum-stock-compiler* name type
                  (if (= n 1) '(lambda (17) nil) body))
              (setq returned t))
          (museum-stock-record (format nil "compile-exit-~D" n) returned)))))

(defun museum-stock-sedit-monitor ()
  (loop for n from 1 to 2
        do (loop until (il:infilep (format nil "{UNIX}/state/stock-compile-exit-~D.sexp" n))
                 do (il:dismiss 20))
           (il:dismiss 350)
           (museum-stock-record (format nil "sedit-after-~D" n)
             (museum-stock-sedit-state *museum-stock-context*)))
  (setq sedit::*compile-fn* *museum-stock-compiler*))

(setq *museum-stock-context*
  (sedit::sedit (copy-tree '(lambda (x) (+ x 17)))
    (list :name 'museum-stock-function :type 'il:fns
          :region (il:createregion 585 470 510 230) :select-structure 17
          :completion-fn 'museum-stock-completion)
    '(:dontwait)))
(setq sedit::*compile-fn* 'museum-stock-compile)
(museum-stock-record "sedit-ready" (museum-stock-sedit-state *museum-stock-context*))
(il:add.process '(museum-stock-sedit-monitor)))
'''

STOCK_TEDIT_GUEST = '(progn\n' + STOCK_COMMON + r'''
(defvar *museum-stock-win* nil)
(defvar *museum-stock-text* nil)
(defvar *museum-stock-mode* :ui)
(defvar *museum-stock-rich* "{UNIX}/state/museum-stock-rich.tedit")

(defun museum-stock-body (text)
  (il:coercetextstream (il:copytextstream text) 'il:string))

(defun museum-stock-weights (text)
  (loop for n in '(1 2 3 4 5 6 7)
        collect (getf (il:tedit.get.looks text n) 'il::weight)))

(defun museum-stock-tedit-state ()
  (let ((text *museum-stock-text*))
    (list (museum-stock-body text)
          (il:tedit.streamchangedp text)
          (il:textprop text 'il::active)
          (il:textprop text 'il:copyonly)
          (il:textprop text 'il:readonly)
          (eq (il:tty.process) (il:windowprop *museum-stock-win* 'il:process))
          (let ((file (il:textprop text 'il::filename)))
            (and file (string-downcase (string (il:filenamefield file 'il::name))))))))

(defun museum-stock-filter (text code)
  (declare (ignore text))
  (case code (33 nil) (63 35) (126 8) (t t)))

(defun museum-stock-put-hook (text file phase)
  (declare (ignore text))
  (museum-stock-record (string-downcase (format nil "~A-~A" *museum-stock-mode* phase))
    (list (not (null file)) (museum-stock-tedit-state)))
  (cond ((and (eq *museum-stock-mode* :veto) (eq phase 'il::before)) 'il::|DON'T|)
        ((and (eq *museum-stock-mode* :late) (eq phase 'il::after))
         (museum-stock-record "late-file-before-error" (not (null (il:infilep file))))
         (error "Synthetic scratch After callback failure"))))

(defun museum-stock-await-body (body)
  (loop until (equal body (museum-stock-body *museum-stock-text*)) do (il:dismiss 20)))

(defun museum-stock-await-prompt (on)
  (loop until (if on
                  (and (il:textprop *museum-stock-text* 'il:copyonly)
                       (eq (il:tty.process)
                           (il:windowprop (il:getpromptwindow *museum-stock-win*) 'il:process)))
                  (not (il:textprop *museum-stock-text* 'il:copyonly)))
        do (il:dismiss 20)))

(defun museum-stock-await-look (bold)
  (loop until (eq bold (eq 'il::bold
                          (getf (il:tedit.get.looks *museum-stock-text* 1) 'il::weight)))
        do (il:dismiss 20)))

(defun museum-stock-puts ()
  (let ((text *museum-stock-text*))
    (il:tedit.insert text "!" 8)
    ;; A missing directory auto-creates under UNIX; use an ordinary file as
    ;; the parent obstruction so OPENSTREAM cannot create this output.
    (with-open-file (s "{UNIX}/state/museum-blocked" :direction :output :if-exists :error)
      (write-line "scratch obstruction" s))
    (loop for (mode file) in '((:veto "{UNIX}/state/museum-veto.tedit")
                              (:open "{UNIX}/state/museum-blocked/sub.tedit")
                              (:late "{UNIX}/state/museum-late.tedit")
                              (:retry "{UNIX}/state/museum-retry.tedit"))
          do (setq *museum-stock-mode* mode)
             (let ((result (handler-case
                               (if (il:tedit.put text file nil nil nil t) :stream :nil)
                             (error () :error))))
               (museum-stock-record (string-downcase (format nil "~A-result" mode))
                 (list result (museum-stock-tedit-state)))))))

(defun museum-stock-tedit-monitor ()
  (museum-stock-await-body "A#")
  (museum-stock-record "filtered" (museum-stock-tedit-state))
  (museum-stock-await-body "A")
  (museum-stock-record "substituted-command" (museum-stock-tedit-state))
  (museum-stock-await-body "Sparrow")
  (museum-stock-record "regular" (museum-stock-weights *museum-stock-text*))
  (il:tedit.setsel *museum-stock-text* 1 3)
  (museum-stock-record "selected" :ready)
  (museum-stock-await-look t)
  (museum-stock-record "bold" (museum-stock-weights *museum-stock-text*))
  (museum-stock-await-look nil)
  (museum-stock-record "unbold" (museum-stock-weights *museum-stock-text*))
  (museum-stock-await-look t)
  (museum-stock-record "bold-again" (museum-stock-weights *museum-stock-text*))
  (museum-stock-await-prompt t)
  (museum-stock-record "cancel-prompt" (museum-stock-tedit-state))
  (museum-stock-await-prompt nil)
  (il:dismiss 250)
  (museum-stock-record "cancelled" (museum-stock-tedit-state))
  (setq *museum-stock-mode* :save)
  (museum-stock-await-prompt t)
  (museum-stock-record "save-prompt" (museum-stock-tedit-state))
  (museum-stock-await-prompt nil)
  (loop until (and (il:infilep *museum-stock-rich*)
                   (not (il:textprop *museum-stock-text* 'il::active))
                   (not (il:tedit.streamchangedp *museum-stock-text*)))
        do (il:dismiss 20))
  (let ((reopened (il:opentextstream *museum-stock-rich*)))
    (museum-stock-record "reopened" (list (museum-stock-body reopened)
                                          (museum-stock-weights reopened)))
    (il:closef reopened))
  (museum-stock-record "saved" (museum-stock-tedit-state))
  (museum-stock-puts))

(setq *museum-stock-win* (il:createw (il:createregion 580 120 520 350) "Museum Stock TEdit"))
(setq *museum-stock-text* (il:textstream (il:tedit nil *museum-stock-win*)))
(il:textprop *museum-stock-text* 'il::charfn 'museum-stock-filter)
(il:textprop *museum-stock-text* 'il::putfn 'museum-stock-put-hook)
(il::tedit.buttons.build)
(museum-stock-record "tedit-ready" (museum-stock-tedit-state))
(il:add.process '(museum-stock-tedit-monitor)))
'''


def invoke(*args):
    out = subprocess.run([sys.executable, str(HARNESS), *args], cwd=ROOT,
                         check=True, capture_output=True, text=True, timeout=90)
    return json.loads(out.stdout)


def parse_dump(data):
    """Validate row structure; only comparison to a pinned digest proves equality."""
    entries = [tuple(line.split("\t")) for line in data.splitlines()]
    if any(len(item) != 4 or not all(item) for item in entries):
        raise ValueError("expected four nonempty TSV fields per row")
    if not entries or entries[0][:3] != ("schema", "1", "charcodes"):
        raise ValueError("invalid binding dump header")
    limit = int(entries[0][3])
    if limit != 65535 or entries[-1] != ("end", "1", "complete", str(limit)):
        raise ValueError("incomplete binding scan or unexpected character domain")
    body = entries[1:-1]
    kinds = {"sedit-direct", "sedit-symbol", "sedit-syntax", "sedit-meta",
             "tedit-function", "tedit-meta"}
    index = {}
    counts = dict.fromkeys(kinds, 0)
    for kind, code, name, value in body:
        if kind not in kinds:
            raise ValueError(f"unknown kind: {kind}")
        if kind.endswith(("-meta", "-symbol")):
            if code != "-":
                raise ValueError(f"unexpected numeric field in {kind}")
            key = kind, name
        else:
            if (not code.isascii() or not code.isdecimal() or len(code) > 5
                    or str(int(code)) != code or not 0 <= int(code) <= limit):
                raise ValueError(f"invalid charcode: {code}")
            key = kind, int(code)
        if key in index:
            raise ValueError(f"duplicate input: {key}")
        index[key] = value
        counts[kind] += 1
    if not all(counts.values()):
        raise ValueError("missing command families")
    if counts["sedit-meta"] != 1 or counts["tedit-meta"] != 1:
        raise ValueError("unexpected metadata")
    if counts["sedit-direct"] + counts["sedit-symbol"] != int(index["sedit-meta", "hash-count"]):
        raise ValueError("SEdit hash count disagrees with enumeration")
    named = sum(kind == "tedit-function" and value.startswith("((")
                for kind, _, _, value in body)
    if named != int(index["tedit-meta", "named-count"]):
        raise ValueError("TEdit named action count disagrees with raw lookup")
    if any(("sedit-direct", code) in index for kind, code in index if kind == "sedit-syntax"):
        raise ValueError("SEdit syntax rows must exclude shadowed codes")
    canonical = "\n".join("\t".join(item) for item in sorted(body)) + "\n"
    return {"counts": counts, "sha256": sha256(canonical.encode("utf-8")).hexdigest()}


def check_launch(started):
    for key, expected in EXPECTED_LAUNCH.items():
        if started["launch_plan"].get(key) != expected:
            raise ValueError(f"unexpected launch identity: {key}")


def stop_probe(session):
    stopped = invoke("stop", session)
    return {key: stopped[key] for key in
            ("status", "termination_reason", "forced_stop", "state_may_be_incomplete",
             "private_sysout", "base_sysout_after", "live_processes")}


def install_probe(session, started, guest_form):
    check_launch(started)
    guest = SESSIONS / session / started["generation"] / "guest"
    with (guest / PROBE).open("x", encoding="ascii") as file:
        file.write(guest_form)
    invoke("type", session, EVALUATE)
    return guest


def probe(session):
    """Start, sample, and stop; never use an already-running user's session."""
    started = invoke("start", session)
    try:
        guest = install_probe(session, started, GUEST)
        invoke("key", session, "Return")
        deadline = time.monotonic() + 25
        while time.monotonic() < deadline:
            path = guest / OUTPUT
            if path.is_file():
                raw = path.read_bytes()
                # The writer may still have a partial row buffered.
                if raw.endswith((b"end\t1\tcomplete\t65535\n", b"end\t1\tcomplete\t65535\r")):
                    result = describe_dump(raw)
                    break
            time.sleep(0.15)
        else:
            invoke("screenshot", session, "editor-dump-incomplete")
            raise TimeoutError("no complete editor dispatch dump; see private session logs")
        result.update(session=session, generation=started["generation"],
                      guest_probe_sha256=sha256(GUEST.encode("ascii")).hexdigest(),
                      capture=invoke("screenshot", session, "startup-scratch-contexts"))
    finally:
        stopped = stop_probe(session)
    result["stop"] = stopped
    if result["stop"]["base_sysout_after"]["sha256"] != EXPECTED_LAUNCH["source_sysout_sha256"]:
        raise ValueError("base sysout changed during dispatch sampling")
    return result


def read_witness(guest, filename, timeout=10):
    """Wait for a small line-oriented file from this probe in the private guest."""
    deadline = time.monotonic() + timeout
    path = guest / filename
    while time.monotonic() < deadline:
        try:
            data = path.read_bytes()
        except FileNotFoundError:
            data = b""
        if data.endswith((b"\r", b"\n")):
            return data.decode("ascii").strip()
        time.sleep(0.06)
    raise TimeoutError(f"guest did not finish {filename}")


def probe_prompts(session):
    """Exercise a scratch TEdit prompt process and the dirty finish guard."""
    started = invoke("start", session)
    try:
        # The fresh XCL Exec submits a balanced form without a Return. Do not
        # accidentally deliver one extra Return to a prompt it opens.
        guest = install_probe(session, started, PROMPT_GUEST)
        records = {}
        captures = []

        def witness(name):
            records[name] = read_witness(guest, f"{name}.sexp")

        def input_case(name, text, trial, *, finishes=False):
            witness(f"{name}-during")
            invoke("type", session, text)
            if trial != ";":
                invoke("key", session, trial)
            if not finishes:
                time.sleep(0.20)
                if (guest / f"{name}-after.sexp").exists():
                    raise AssertionError(f"{name} unexpectedly finished before Return")
                if name == "default-escape":
                    captures.append(invoke("screenshot", session, "escape-still-in-prompt"))
                invoke("key", session, "Return")
            witness(f"{name}-after")

        witness("fixture-ready")
        input_case("default-tab", "tabbed", "Tab")
        input_case("default-escape", "alpha", "Escape")
        input_case("default-ctrl-x", "beta", "ctrl+x", finishes=True)
        input_case("custom-semicolon", "saw;", ";")
        for choice, button in (("right", "3"), ("left", "1")):
            name = f"quit-{choice}"
            witness(f"{name}-waiting")
            if choice == "right":
                captures.append(invoke("screenshot", session, "dirty-finish-confirmation"))
            invoke("mouse", session, "800", "465", "--button", button, "--phase", "down")
            time.sleep(0.18)
            invoke("mouse", session, "800", "465", "--button", button, "--phase", "up")
            witness(f"{name}-after")
            captures.append(invoke("screenshot", session, f"dirty-finish-{choice}"))
    except (AssertionError, TimeoutError):
        invoke("screenshot", session, "unfinished-prompt-probe")
        raise
    finally:
        stopped = stop_probe(session)
    return {"session": session, "generation": started["generation"], "records": records,
            "guest_probe_sha256": sha256(PROMPT_GUEST.encode("ascii")).hexdigest(),
            "captures": captures, "stop": stopped}


def probe_abort(session):
    """Exercise real SEdit Abort in an isolated edit with a log-only callback."""
    started = invoke("start", session)
    try:
        guest = install_probe(session, started, ABORT_GUEST)
        read_witness(guest, "abort-ready.sexp")
        invoke("type", session, "41")
        captures = []
        records = {}
        for index, (choice, button) in enumerate((("right", "3"), ("left", "1")), 1):
            stem = f"sedit-confirm-{index}"
            invoke("key", session, "Scroll_Lock+a")
            records[f"{stem}-before"] = read_witness(guest, f"{stem}-before.sexp")
            time.sleep(0.15)
            captures.append(invoke("screenshot", session, f"sedit-ask-before-{choice}"))
            invoke("mouse", session, "820", "210", "--button", button, "--phase", "down")
            time.sleep(0.18)
            invoke("mouse", session, "820", "210", "--button", button, "--phase", "up")
            records[f"{stem}-after"] = read_witness(guest, f"{stem}-after.sexp")
            if choice == "right":
                time.sleep(0.20)
                if (guest / "sedit-completion.sexp").exists():
                    raise AssertionError("completion unexpectedly ran after rejecting Abort")
            else:
                completion = read_witness(guest, "sedit-completion.sexp")
            captures.append(invoke("screenshot", session, f"sedit-after-{choice}"))
    finally:
        stopped = stop_probe(session)
    return {"session": session, "generation": started["generation"], "completion": completion,
            "records": records,
            "guest_probe_sha256": sha256(ABORT_GUEST.encode("ascii")).hexdigest(),
            "captures": captures, "stop": stopped}


def describe_replay(raw):
    """Check replay shape, control transitions, and enumerate consumed route codes."""
    lines = raw.decode("ascii").splitlines()
    if not lines or lines[-1] != "end\t65536\tcomplete":
        raise ValueError("missing replay completion")
    expected_tail = ["shadow\t65536\t40", "default\t65536\t40",
                     "default\t65538\t40", "queued\t65540\tEXTERNAL",
                     "syntax\t65541\tLEFTPAREN"]
    if lines[-7:-2] != expected_tail or not lines[-2].startswith("sedit-defaults\t65536\t"):
        raise ValueError("shadow/escape/queued-command branches diverged")
    routes = {"direct": {}, "syntax": {}, "tedit": {}}
    unbound = {}
    for line in [*lines[:-7], lines[-2]]:
        kind, value, payload = line.split("\t")
        n = int(value)
        if kind in ("sedit-defaults", "tedit-unbound"):
            if kind in unbound or n != 65536:
                raise ValueError("unexpected unbound tally")
            unbound[kind] = int(payload)
        elif kind not in routes or n in routes[kind] or not 0 <= n < 65536:
            raise ValueError(f"invalid replay route: {line}")
        else:
            routes[kind][n] = payload
    if routes["direct"].keys() & routes["syntax"].keys():
        raise ValueError("SEdit tried both direct and syntax for one ordinary code")
    if (unbound.get("sedit-defaults") != 65536 - len(routes["direct"]) - len(routes["syntax"])
            or unbound.get("tedit-unbound") != 65536 - len(routes["tedit"])):
        raise ValueError("replay totals disagree with domain")
    canonical = "\n".join(lines) + "\n"
    return {"routes": routes, "unbound": unbound, "control": expected_tail,
            "sha256": sha256(canonical.encode("ascii")).hexdigest(),
            "raw_tsv_sha256": sha256(raw).hexdigest()}


def probe_replay(session):
    started = invoke("start", session)
    try:
        guest = install_probe(session, started, REPLAY_GUEST)
        deadline = time.monotonic() + 45
        path = guest / "editor-replay.tsv"
        while time.monotonic() < deadline:
            raw = path.read_bytes() if path.is_file() else b""
            if raw.endswith((b"end\t65536\tcomplete\r", b"end\t65536\tcomplete\n")):
                result = describe_replay(raw)
                break
            time.sleep(0.08)
        else:
            raise TimeoutError("editor replay did not finish")
        result.update(session=session, generation=started["generation"],
                      guest_probe_sha256=sha256(REPLAY_GUEST.encode("ascii")).hexdigest(),
                      capture=invoke("screenshot", session, "controlled-editor-replay"))
    except (TimeoutError, ValueError):
        invoke("screenshot", session, "unfinished-editor-replay")
        raise
    finally:
        stopped = stop_probe(session)
    result["stop"] = stopped
    return result


def describe_menus(raw):
    rows = raw.decode("utf-8").splitlines()
    if not rows or rows[-1] != "end\t0\t(:COMPLETE)":
        raise ValueError("missing menu completion")
    counts = dict.fromkeys(("sedit-help", "sedit-attached", "tedit-title", "tedit-buttons",
                           "tedit-expanded", "tedit-character", "tedit-paragraph", "tedit-page"), 0)
    keys = set()
    for row in rows[:-1]:
        family, path, descriptor = row.split("\t", 2)
        key = family, path
        if family not in counts or key in keys or not descriptor.startswith("("):
            raise ValueError(f"unknown or duplicate menu row: {key}")
        if "." in path and (family, path.rpartition(".")[0]) not in keys:
            raise ValueError(f"menu child has no preceding parent: {key}")
        counts[family] += 1
        keys.add(key)
    if not all(counts.values()):
        raise ValueError("missing menu families")
    canonical = "\n".join(rows) + "\n"
    return {"counts": counts, "sha256": sha256(canonical.encode("utf-8")).hexdigest(),
            "raw_tsv_sha256": sha256(raw).hexdigest()}


def probe_menus(session):
    started = invoke("start", session)
    try:
        guest = install_probe(session, started, MENU_GUEST)
        deadline = time.monotonic() + 35
        path = guest / "editor-menus.tsv"
        while time.monotonic() < deadline:
            raw = path.read_bytes() if path.is_file() else b""
            if raw.endswith((b"end\t0\t(:COMPLETE)\r", b"end\t0\t(:COMPLETE)\n")):
                result = describe_menus(raw)
                break
            time.sleep(0.08)
        else:
            raise TimeoutError("editor menu enumeration did not finish")
        result.update(session=session, generation=started["generation"],
                      guest_probe_sha256=sha256(MENU_GUEST.encode("ascii")).hexdigest(),
                      capture=invoke("screenshot", session, "editor-menu-inventory"))
        # Give the document the TTY, then activate the same visible Bold button
        # with and without Shift. Only this targeted dispatch is neutralized.
        invoke("mouse", session, "608", "465", "--button", "1", "--phase", "down")
        time.sleep(0.18)
        invoke("mouse", session, "608", "465", "--button", "1", "--phase", "up")
        invoke("mouse", session, "230", "772", "--button", "1", "--phase", "down")
        time.sleep(0.18)
        invoke("mouse", session, "230", "772", "--button", "1", "--phase", "up")
        plain = read_witness(guest, "editor-button-1.sexp")
        invoke("gesture", session, "230", "772", "--button", "1", "--key", "Shift_L",
               "--hold", "0.2")
        shifted = read_witness(guest, "editor-button-2.sexp")
        result["button_codes"] = [int(plain), int(shifted)]
    except (TimeoutError, ValueError):
        invoke("screenshot", session, "unfinished-editor-menu-inventory")
        raise
    finally:
        stopped = stop_probe(session)
    result["stop"] = stopped
    return result


def probe_stock(session, *, editor):
    guest_form = {"sedit": STOCK_SEDIT_GUEST, "tedit": STOCK_TEDIT_GUEST}[editor]
    started = invoke("start", session)
    records = {}
    captures = []
    try:
        guest = install_probe(session, started, guest_form)

        def witness(name):
            filename = f"stock-{name}.sexp"
            records[name] = read_witness(guest, filename, timeout=15)

        def capture(label):
            captures.append(invoke("screenshot", session, label))

        def key(*keys):
            invoke("key", session, *keys)

        def type_in(text):
            invoke("type", session, text)

        def mouse(x, y, button, phase):
            invoke("mouse", session, str(x), str(y), "--button", str(button), "--phase", phase)

        def held(x, y, button, *points):
            mouse(x, y, button, "down")
            try:
                time.sleep(0.20)
                for px, py in points:
                    invoke("mouse", session, str(px), str(py))
                    time.sleep(0.22)
            finally:
                mouse(*(points[-1] if points else (x, y)), button, "up")

        witness(f"{editor}-ready")
        if editor == "sedit":
            type_in("41")
            for n in (1, 2):
                key("ctrl+c")
                witness(f"completion-{n}")
                witness(f"compile-before-{n}")
                if n == 1:
                    time.sleep(0.35)
                    capture("compile-debugger")
                    held(200, 154, 1)
                    type_in("^")
                    key("Return")
                witness(f"compile-exit-{n}")
                witness(f"sedit-after-{n}")
                capture(f"compile-attempt-{n}")
        else:
            type_in("A!?")
            witness("filtered")
            type_in("~")
            witness("substituted-command")
            key("BackSpace")
            type_in("Sparrow")
            witness("regular")
            witness("selected")
            held(230, 772, 1)
            witness("bold")
            capture("bold-selected-run")
            for _ in range(2):
                invoke("gesture", session, "230", "772", "--button", "1", "--key", "Shift_L",
                       "--hold", "0.2")
                try:
                    records["unbold"] = read_witness(guest, "stock-unbold.sexp", timeout=0.8)
                    records["unbold-input"] = "shift-button"
                    break
                except TimeoutError:
                    # Shift is sampled by the guest callback, possibly after
                    # the harness has released it. The journal retains retries.
                    pass
            else:
                # Physical Meta-B is the distinct stock keyboard Bold Off
                # leaf. Never report a modifier-menu success on this branch.
                key("Scroll_Lock+Shift_L+b")
                witness("unbold")
                records["unbold-input"] = "meta-shift-b"
            held(230, 772, 1)
            witness("bold-again")
            held(890, 336, 2, (940, 211))
            witness("cancel-prompt")
            capture("native-put-prompt")
            key("Return")
            witness("cancelled")
            held(890, 336, 2, (940, 211))
            witness("save-prompt")
            type_in("{UNIX}/state/museum-stock-rich.tedit")
            key("ctrl+x")
            for name in ("ui-before", "save-before", "save-after", "reopened", "saved",
                         "veto-before", "veto-result", "open-before", "open-result", "late-before",
                         "late-after", "late-file-before-error", "late-result", "retry-before",
                         "retry-after", "retry-result"):
                witness(name)
            for name in ("ui-after", "veto-after", "open-after"):
                if (guest / f"stock-{name}.sexp").exists():
                    witness(name)
            capture("tedit-after-retry")
    except (AssertionError, TimeoutError):
        invoke("screenshot", session, f"unfinished-stock-{editor}")
        raise
    finally:
        stopped = stop_probe(session)
    if (stopped["status"] != "stopped" or any(stopped["live_processes"].values())
            or stopped["private_sysout"]["status"] != "absent"
            or stopped["base_sysout_after"]["sha256"] != EXPECTED_LAUNCH["source_sysout_sha256"]):
        raise ValueError("stock probe failed pinned cleanup checks")
    files = {}
    if editor == "tedit":
        for name in ("museum-stock-rich.tedit", "museum-veto.tedit", "museum-blocked/sub.tedit",
                     "museum-late.tedit", "museum-retry.tedit"):
            path = guest / name
            if path.is_file():
                data = path.read_bytes()
                files[name] = {"bytes": len(data), "sha256": sha256(data).hexdigest(),
                               "trailer": data[-2:].hex()}
    return {"session": session, "generation": started["generation"], "records": records,
            "guest_probe_sha256": sha256(guest_form.encode("ascii")).hexdigest(),
            "record_sha256": sha256(json.dumps(records, sort_keys=True).encode("ascii")).hexdigest(),
            "run_sha256": sha256((guest.parent / "run.json").read_bytes()).hexdigest(),
            "actions_sha256": sha256((guest.parent / "actions.jsonl").read_bytes()).hexdigest(),
            "captures": captures, "files": files, "stop": stopped}


def probe_stock_sedit(session):
    return probe_stock(session, editor="sedit")


def probe_stock_tedit(session):
    return probe_stock(session, editor="tedit")


def describe_dump(raw):
    return {**parse_dump(raw.decode("utf-8")), "raw_tsv_sha256": sha256(raw).hexdigest()}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("session", nargs="?", help="unique disposable session name")
    action = cli.add_mutually_exclusive_group()
    action.add_argument("--dump", type=Path, help="analyze an existing TSV without starting Medley")
    action.add_argument("--prompts", action="store_true", help="exercise TEdit prompt and dirty Quit")
    action.add_argument("--abort", action="store_true", help="exercise SEdit dirty Abort")
    action.add_argument("--replay", action="store_true", help="replay all codes through neutralized command dispatch")
    action.add_argument("--replay-dump", type=Path, help="analyze an existing replay TSV")
    action.add_argument("--menus", action="store_true", help="enumerate live editor menu and control records")
    action.add_argument("--menu-dump", type=Path, help="analyze an existing editor menu TSV")
    action.add_argument("--stock-sedit", action="store_true", help="exercise native Done & Compile")
    action.add_argument("--stock-tedit", action="store_true", help="exercise native TEdit looks and Put")
    args = cli.parse_args()
    if bool(args.session) == bool(args.dump or args.replay_dump or args.menu_dump):
        cli.error("specify either a session name or an offline TSV option")
    if args.dump:
        result = describe_dump(args.dump.read_bytes())
    elif args.replay_dump:
        result = describe_replay(args.replay_dump.read_bytes())
    elif args.menu_dump:
        result = describe_menus(args.menu_dump.read_bytes())
    else:
        runner = (probe_prompts if args.prompts else probe_abort if args.abort else
                  probe_replay if args.replay else probe_menus if args.menus else
                  probe_stock_sedit if args.stock_sedit else probe_stock_tedit if args.stock_tedit else probe)
        result = runner(args.session)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
