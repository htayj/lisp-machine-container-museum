#!/usr/bin/env python3
"""Exercise selected release 466 functions using SBCL and licensed sys.sct sources."""

import argparse
import hashlib
from pathlib import Path
import subprocess
import sys


def read_source(root, filename, digest, spans):
    data = (root / filename).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"unexpected source revision: {filename}")
    lines = data.decode("latin1").split("\n")
    return "\n".join(
        line for first, last in spans for line in lines[first - 1:last]
        # On Genera these declarations name multiple values. SBCL reads them as types.
        if not line.lstrip().startswith("(declare (values ")
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("statice", type=Path, help="licensed sys.sct/statice directory, with cp and dynamic-windows siblings")
    args = parser.parse_args()
    source = [PRELUDE]
    for filename, digest, spans in [
        ("model/function-level.lisp.~249~", "ed3c03b729b3891651077b3c23a15fbe89c549924e6774c55d21b38c2ae06014",
         [(2027, 2072), (2074, 2094)]),
        ("model/query.lisp.~47~", "68744428c395aa2ae754dc46954d92dd989a63499ec204b0e9abeeea0fafdfda",
         [(1789, 1811)]),
        ("model/update-schema.lisp.~29~", "8055eb4de60abddd3f15d324c444ccfe76eecbd9ccd17551ffcefa8c854599fe",
         [(844, 867)]),
        ("development/browser.lisp.~41~", "7fa700d6a1bbc212e7a7dd1dc2715c49482daca6d781fcf08475421f71fbbb7d",
         [(827, 860)]),
        ("storage/b-set.lisp.~14~", "a843177e94f55fd093f4b3ca7f6461f45a02cc1f14a2c75cecefc297895b66b9",
         [(262, 275)]),
    ]:
        source.append(read_source(args.statice, filename, digest, spans))
    # Adapt only the Flavor method declaration and the Lisp Machine inequality glyph.
    remote_methods = read_source(
        args.statice, "file/remote.lisp.~263~",
        "4adcd6d519d07e6435968015e872cf11fc3043322a5219d5c3a5f7d18fb6c4c6",
        [(248, 260), (356, 360)],
    )
    source.append(remote_methods.replace("(defmethod ", "(flavor-method ")
                  .replace(chr(26), "/="))
    source.append(CHECKS)
    source.append(FETCH_SETUP)
    source.append(read_source(
        args.statice, "development/browser.lisp.~41~",
        "7fa700d6a1bbc212e7a7dd1dc2715c49482daca6d781fcf08475421f71fbbb7d",
        [(676, 701)],
    ))
    source.append(FETCH_CHECKS)
    source.append(Path(__file__).with_name("statice-presentation-oracle.lisp").read_text())
    source.append(read_source(
        args.statice, "development/browser.lisp.~41~",
        "7fa700d6a1bbc212e7a7dd1dc2715c49482daca6d781fcf08475421f71fbbb7d",
        [(374, 390), (1038, 1041), (1053, 1060), (1068, 1071), (1078, 1083)],
    ))
    source.append(read_source(
        args.statice.parent, "dynamic-windows/mouse-handler-lookup.lisp.~33~",
        "601385c017301e7158599b8dfe235650a1f5dee06a7944fc701ce8a4a491d716",
        [(1970, 2082)],
    ))
    source.append("(verify-presentation-routing)")
    parser = read_source(
        args.statice.parent, "dynamic-windows/core-types.lisp.~34~",
        "3ff0511b6fcfd6b8d5583b6f5dd96bc7e651ac5ee49147ea50cb5126fbd2f927",
        [(1404, 1413)],
    )
    source.append("(install-register-parser '(" + parser + "))")
    source.append(read_source(
        args.statice.parent, "cp/substrate-commands.lisp.~6~",
        "558f085cc3953de3f831e4e9e195104303e9e6331861a9ed629b550870fb4f44",
        [(247, 257), (262, 272)],
    ))
    source.append("(verify-register-parser)")
    return subprocess.run(["sbcl", "--script", "/dev/stdin"], input="\n".join(source),
                          text=True).returncode


PRELUDE = r'''
(defpackage :sys (:export :with-data-stack :array-register :downward-funarg))
(defmacro sys:with-data-stack (&body body) `(progn ,@body))
(declaim (declaration sys:array-register sys:downward-funarg))
(defun get-attribute-definition (name type) (declare (ignore type))
  (cdr (assoc name '((a r a) (b r b) (c s c)))))
(defun function-relation-tag (x) (first x))
(defun function-is-attribute-tag (x) (second x))
(defun function-full-name (x) (second x))
(defun no-function-named (x) (error "missing ~a" x))
(defun find-rid-array-sorted (&rest args) (declare (ignore args)) #(0 9 7 4))
(defun find-tuple-handle-given-rid (rid relation) (declare (ignore relation)) rid)
(defun must-fail (thunk) (assert (handler-case (progn (funcall thunk) nil) (error () t))))
(defpackage :lisp (:use) (:import-from :cl :ecase :lambda :ignore :gethash) (:export :ecase :lambda :ignore :gethash))
(defpackage :statice-model (:use :cl))
(defvar *internal-null-value* (gensym))
(defun statice-model::known-entity-handle-domain (entity) entity)
(defun statice-model::domain-handle-database (domain) domain)
(defun functional-database-schema-table (db) db)
(defun statice-model::attribute-handle-type (att) att)
(defun statice-model::indexable-p (type) (eq type :indexed))
(defun indexed-field (entity) (gethash :current entity))
(defun opaque-field (entity) (declare (ignore entity)) (error "Excluded field was read"))
(defconstant *node-header-size* 3)
(defun node-count (node) (ldb (byte 12 1) (aref node 2)))
(defpackage :fs (:export :merge-pathnames))
(defvar *plan*)
(defvar *version*)
(defvar *events*)
(defun get-real-schema (path) (declare (ignore path)) 1)
(defun schema-version (schema) schema)
(defun database-schema-version () *version*)
(defun form-update-plan (schema) (declare (ignore schema)) *plan*)
(defun open-database (path tolerant) (assert tolerant) (push :open *events*) path)
(defmacro with-current-database ((db) &body body) (declare (ignore db)) `(progn ,@body))
(defmacro with-transaction (() &body body) `(progn (push :enter *events*) ,@body))
(defun perform-update-plan (plan db schema)
  (assert (and (equal plan '(:change)) (eq db :test) (= schema 1)))
  (push :apply *events*))

;; Flavor slots used by the selected remote-server and remote-page methods.
(defvar uid-1) (defvar uid-2) (defvar uid-3)
(defvar remote-ids) (defvar *count-server-invalidations*)
(defvar *flushed-files*) (defvar *page-data-state*)
(defvar pessimistic-state) (defvar *selective-pessimism*)
(defconstant %uninitialized 0) (defconstant %invalid 1)
(defmacro data-state () '*page-data-state*)
(defmacro with-lock ((lock) &body body)
  (declare (ignore lock))
  `(progn ,@body))
(defmacro flavor-method ((operation flavor) arguments &body body)
  (declare (ignore flavor))
  `(defun ,operation ,arguments ,@body))
(defun flush-cache (file) (push file *flushed-files*))
'''

CHECKS = r'''
(let ((st (make-hash-table)))
  (dolist (key '(a b c)) (setf (gethash key st) key))
  (flet ((sorts (x) (process-dynamic-order-by-clauses 'sample x st))
         (filters (x) (process-dynamic-where-clauses 'sample x st nil)))
    (assert (equal (sorts '(a ascending b descending)) '((b :descending) (a :ascending))))
    (assert (equal (filters '(and (a = 3) (b < 4))) '(b (< 4) a (= 3))))
    (dolist (x '((a = 3) ((a = 3)) (:and (a = 3)) (and (a = 3))))
      (assert (equal (filters x) '(a (= 3)))))
    (must-fail (lambda () (sorts '(a ascending c descending))))
    (must-fail (lambda () (filters '(and (a = 3) (c = 3)))))
    (must-fail (lambda () (sorts '(a))))
    (must-fail (lambda () (sorts '(a :ascending))))
    (loop for limit in '(nil -1 0 1 2 4)
          for expected in '((9 7 4) (9) (9) (9) (9 7) (9 7 4)) do
      (let ((seen nil))
        (map-relation-sorted (lambda (id) (push id seen)) 'r nil nil nil limit)
        (assert (equal (reverse seen) expected))))))
(flet ((run (plan version preview force reply)
         (let ((*plan* plan) (*version* version) (*events* nil)
               (*query-io* (make-two-way-stream (make-string-input-stream reply)
                                                (make-string-output-stream))))
           (let ((outcome (handler-case
                              (update-schema :test :silent t :no-effect preview :force force)
                            (error (e)
                              (unless (search "Someone else updated" (princ-to-string e))
                                (error e))
                              :stale))))
             (list outcome (reverse *events*))))))
  (assert (equal (run nil 1 nil t "") '(nil nil)))
  (assert (equal (run '(:change) 1 t t "") '(t nil)))
  (assert (equal (run '(:change) 1 nil nil "no") '(t nil)))
  (assert (equal (run '(:change) 1 nil t "") '(t (:open :enter :apply))))
  (assert (equal (run '(:change) 2 nil t "") '(:stale (:open :enter)))))
(let ((row (make-hash-table)) (old (make-hash-table)) (proposed (make-hash-table)))
  (setf (get 'indexed-field 'statice-function) '(r a)
        (get 'opaque-field 'statice-function) '(r b)
        (gethash 'a row) :indexed (gethash 'b row) :opaque
        (gethash :current row) 2 (gethash 'indexed-field old) 1
        (gethash 'opaque-field old) :old (gethash 'opaque-field proposed) :new)
  (flet ((compare-fields (mode) (compare-entity-attributes row (list old proposed) mode)))
    (assert (compare-fields :changed))
    (assert (null (compare-fields :all)))
    (setf (gethash 'indexed-field proposed) 3)
    (assert (null (compare-fields :changed)))
    (setf (gethash 'indexed-field old) 2)
    (assert (compare-fields :all))
    (remhash :current row)
    (setf (gethash 'indexed-field old) nil)
    (assert (null (compare-fields :changed)))
    (setf (gethash :current row) nil)
    (assert (compare-fields :changed))))
(let ((node #(0 0 6 10 20 40)))
  (loop for key in '(2 10 15 20 22 40 55)
        for result in '((nil 3) (t 3) (nil 4) (t 4) (nil 5) (t 5) (nil 6)) do
    (assert (equal (multiple-value-list (search-node node key)) result))))
(let ((uid-1 1) (uid-2 2) (uid-3 3)
      (remote-ids (make-hash-table)) (*count-server-invalidations* 0)
      (*flushed-files* nil))
  (setf (gethash 32 remote-ids) :one (gethash 41 remote-ids) :two)
  (invalidate-server 1 2 3)
  (assert (and (= (hash-table-count remote-ids) 2)
               (null *flushed-files*) (zerop *count-server-invalidations*)))
  (invalidate-server 1 2 4)
  (assert (and (equal (list uid-1 uid-2 uid-3) '(1 2 4))
               (= *count-server-invalidations* 1)
               (zerop (hash-table-count remote-ids))
               (= (length *flushed-files*) 2)
               (null (set-exclusive-or *flushed-files* '(:one :two)))))
  (setf (gethash 99 remote-ids) :new)
  (invalidate-server 1 2 4)
  (assert (and (= (hash-table-count remote-ids) 1)
               (= *count-server-invalidations* 1) (= (length *flushed-files*) 2))))
(dolist (initial '(0 1 2))
  (dolist (policy '(nil t))
    (dolist (prior '(nil read pessimistic))
      (let ((*page-data-state* initial) (*selective-pessimism* policy)
            (pessimistic-state prior))
        (cache-invalid-error)
        (assert (= *page-data-state* %invalid))
        (assert (eq pessimistic-state
                    (if (eq prior 'read) (and policy 'pessimistic) prior)))))))
(format t "~&Passed 16 query, 5 schema update, 6 Browser, 7 index and 21 cache cases.~%")
'''


FETCH_SETUP = r'''
(defpackage :tv (:export :noting-progress :noting-progress-if :note-progress))
(defpackage :scl (:export :defmethod :allocate-resource :make-instance))
(import 'cl:setf :lisp)
(export 'cl:setf :lisp)
(defpackage :browser-query-probe (:use :cl))
(in-package :browser-query-probe)
(defvar *all-results-sets*)
(defvar *results-set-tick*)
(defvar *progress*)
(defvar *attempts*)
(defvar *counted-rows*)
(defvar *fetched-rows*)

(defmacro scl:defmethod ((name flavor) args &body body)
  (declare (ignore flavor))
  `(defun ,name ,args ,@body))
(defmacro tv:noting-progress ((label) &body body) (declare (ignore label)) `(progn ,@body))
(defmacro tv:noting-progress-if (enabled (label) &body body)
  (declare (ignore enabled label)) `(progn ,@body))
(defun tv:note-progress (n total) (push (list n total) *progress*))
(defmacro with-database ((variable path) &body body)
  (declare (ignore variable path)) `(progn ,@body))
(defmacro with-transaction (() &body body)
  `(loop repeat 2 do
     (incf *attempts*)
     (catch 'retry-fixture (return (progn ,@body)))
     finally (error "fixture exhausted retries")))
(defun scl:allocate-resource (name)
  (assert (eq name 'query-result-set))
  (make-array 1 :adjustable t :fill-pointer 0))
(defun scl:make-instance (name &key entity-type query results)
  (assert (eq name 'results-set))
  (list entity-type query (coerce results 'list)))
(defun type-name (x) x)
(defun count-entities* (type &key where)
  (assert (and (eq type :account) (eq where :fixture)))
  (length *counted-rows*))
(defun for-each* (callback type &key where)
  (assert (and (eq type :account) (eq where :fixture)))
  (let ((rows (pop *fetched-rows*)))
    (dolist (row rows)
      (when (eq row :retry) (throw 'retry-fixture nil))
      (funcall callback row))))
'''

FETCH_CHECKS = r'''
(defun check-fetch (counted fetches expected progress attempts)
  (let ((*counted-rows* counted) (*fetched-rows* fetches)
        (*results-set-tick* 8) (*all-results-sets* (list :before))
        (*attempts* 0) (*progress* nil))
    (let* ((n (count-query :account :fixture))
           (rs (execute-query :account :fixture n)))
      (assert (= n (length counted)))
      (assert (equal rs (list :account :fixture expected)))
      (assert (and (equal *all-results-sets* (list :before rs)) (= *results-set-tick* 9)))
      (assert (equal (reverse *progress*) progress))
      (assert (= *attempts* attempts)))))
(check-fetch '(a b) '((a b c)) '(a b c) '((1 2) (2 2) (3 2)) 2)
(check-fetch '(a b) '(()) nil nil 2)
(check-fetch nil '((c)) '(c) '((1 0)) 2)
(check-fetch '(a b) '((a :retry) (b c)) '(b c) '((1 2) (2 2) (3 2)) 3)
(format t "~&Passed 4 additional Browser count/fetch cases.~%")
'''


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(str(error))
