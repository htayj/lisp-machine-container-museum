#!/usr/bin/env python3
"""Tests and SBCL Statice-466 model-dumper oracle for scripts/export-cartulary-statice.py."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "scripts" / "export-cartulary-statice.py"
REAL_SNAPSHOT = REPO_ROOT / "build" / "genera-computer-use" / "nethack-cartulary" / "graph.jsonl"
LIVE_GUEST_DUMP = REPO_ROOT / "docs" / "assets" / "nethack-statice" / "dragon-native-dump.lisp"


def load_exporter():
    spec = importlib.util.spec_from_file_location("export_cartulary_statice", SCRIPT_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


# SBCL Common Lisp oracle implementing the exact Statice 466 model-dumper.lisp
# restore-database + datatypes.lisp unformat-data grammar and type/referential checks.
SBCL_DUMP_ORACLE = r'''
(defpackage :scl (:use :cl) (:export :boolean :with-standard-io-environment))
(defpackage :statice-model (:use :cl) (:export :the-null-value))
(defpackage :statice-user (:use :cl))
(defpackage :nh-graph (:use :cl))
(defpackage :lisp (:use)
  (:import-from :cl :string :integer :single-float :double-float :symbol :nil :t)
  (:export :string :integer :single-float :double-float :symbol :nil :t))

(defpackage :dump-oracle (:use :cl))
(in-package :dump-oracle)

(defun validate-dump (dump-path)
  (let ((*package* (find-package :cl-user))
        (*read-eval* nil)
        (non-committed nil)
        (committed-domains (make-hash-table :test #'equalp))
        (domains-committed-p nil)
        (relations (make-hash-table :test #'equalp))
        (entities (make-hash-table :test #'eql))
        (seen-uids (make-hash-table :test #'equal))
        (domain-count 0)
        (relation-count 0)
        (index-count 0)
        (entity-count 0)
        (tuple-count 0)
        (tuples-by-rel (make-hash-table :test #'equalp))
        (entities-by-dom (make-hash-table :test #'equalp))
        (sdinfo-schema nil)
        (areas-tuples nil)
        (fact-status-counts (make-hash-table :test #'equal))
        (fact-kind-counts (make-hash-table :test #'equal))
        (bool-null-count 0)
        (bool-true-count 0)
        (bool-false-count 0))
    (with-open-file (in dump-path :direction :input)
      (loop for form = (read in nil :eof)
            until (eq form :eof) do
        (assert (consp form))
        (let ((kw (first form))
              (rest (rest form)))
          (ecase kw
            (:domain
              (assert (not domains-committed-p))
              (let ((desc (first rest)))
                (assert (= (length desc) 4))
                (assert (stringp (first desc)))
                (assert (and (integerp (second desc)) (> (second desc) 0)))
                (assert (member (third desc) '(t nil)))
                (assert (listp (fourth desc)))
                (push desc non-committed)
                (incf domain-count)))
            (:commit-domains
              (assert (not domains-committed-p))
              (loop while non-committed do
                (let ((did-something nil)
                      (remaining nil))
                  (dolist (entry non-committed)
                    (if (every (lambda (p) (gethash p committed-domains)) (fourth entry))
                        (progn
                          (setf (gethash (first entry) committed-domains) entry)
                          (setq did-something t))
                        (push entry remaining)))
                  (assert did-something () "Domain cycle or missing parent")
                  (setq non-committed (nreverse remaining))))
              (setq domains-committed-p t))
            (:relation
              (assert domains-committed-p)
              (let ((rname (first rest))
                    (rarea (second rest))
                    (ridx (third rest))
                    (atts (fourth rest)))
                (assert (stringp rname))
                (assert (and (integerp rarea) (> rarea 0)))
                (assert (member ridx '(t nil)))
                (assert (consp atts))
                (dolist (att atts)
                  (assert (= (length att) 7))
                  (let ((aname (first att))
                        (atype (second att)))
                    (assert (stringp aname))
                    (if (stringp atype)
                        (assert (gethash atype committed-domains) ()
                                "Unknown domain ~S in relation ~S.~S" atype rname aname)
                        (assert (member atype '(cl:string cl:integer cl:single-float
                                                cl:double-float cl:symbol scl:boolean))
                                () "Unexpected attribute type ~S in ~S.~S" atype rname aname))))
                (setf (gethash rname relations) atts)
                (incf relation-count)))
            (:index
              (let* ((rname (first rest))
                     (unique-p (second rest))
                     (case-sens (third rest))
                     (att-names (fourth rest))
                     (atts (gethash rname relations)))
                (assert atts () "Index on unknown relation ~S" rname)
                (assert (member unique-p '(t nil)))
                (assert (member case-sens '(t nil)))
                (assert (consp att-names))
                (dolist (aname att-names)
                  (let ((spec (find aname atts :key #'first :test #'string-equal)))
                    (assert spec () "Index on unknown attribute ~S.~S" rname aname)
                    ;; Statice 466 boolean-handler is not comparable/indexable
                    (assert (not (eq (second spec) 'scl:boolean)) ()
                            "Boolean attribute indexed: ~S.~S" rname aname)))
                (incf index-count)))
            (:entity
              (let* ((desc (first rest))
                     (dname (first desc))
                     (rid (second desc))
                     (w1 (third desc))
                     (w2 (fourth desc))
                     (w3 (fifth desc))
                     (cid (sixth desc))
                     (uid (list w1 w2 w3)))
                (assert (= (length desc) 6))
                (assert (gethash dname committed-domains) () "Entity of unknown domain ~S" dname)
                (assert (and (integerp rid) (> rid 0)))
                (assert (null (gethash rid entities)) () "Duplicate RID ~S" rid)
                (dolist (w uid)
                  (assert (and (integerp w) (>= w 0) (<= w #x7fffffff)) ()
                          "UID word out of non-negative 31-bit range: ~S" w))
                (assert (null (gethash uid seen-uids)) () "Duplicate UID ~S" uid)
                (assert (or (null cid) (eq cid t) (integerp cid)))
                (setf (gethash rid entities) dname)
                (setf (gethash uid seen-uids) t)
                (incf (gethash dname entities-by-dom 0))
                (incf entity-count)))
            (:relation-data
              (let* ((rname (first rest))
                     (cid (second rest))
                     (vals (third rest))
                     (atts (gethash rname relations)))
                (assert atts () "Data for unknown relation ~S" rname)
                (assert (or (null cid) (eq cid t) (integerp cid)))
                (assert (= (length vals) (length atts)) ()
                        "Arity mismatch on ~S: got ~D expected ~D"
                        rname (length vals) (length atts))
                (loop for att in atts
                      for val in vals do
                  (let ((aname (first att))
                        (atype (second att))
                        (no-nulls (seventh att)))
                    (cond
                      ((stringp atype)
                       (if (or (null val) (eql val 0))
                           (assert (not no-nulls) () "Null entity ref on no-nulls ~S.~S" rname aname)
                           (let ((target-dom (gethash val entities)))
                             (assert target-dom () "Dangling entity RID ~S in ~S.~S" val rname aname)
                             (assert (string-equal target-dom atype) ()
                                     "Wrong entity domain ~S for ~S.~S (expected ~S)"
                                     target-dom rname aname atype))))
                      ((eq atype 'scl:boolean)
                       (cond
                         ((eq val 'statice-model::the-null-value)
                          (assert (not no-nulls) () "Null boolean on no-nulls ~S.~S" rname aname)
                          (incf bool-null-count))
                         ((eq val t) (incf bool-true-count))
                         ((null val) (incf bool-false-count))
                         (t (error "Invalid boolean dump value ~S in ~S.~S" val rname aname))))
                      ((eq atype 'cl:string)
                       (if (null val)
                           (assert (not no-nulls) () "Null string on no-nulls ~S.~S" rname aname)
                           (assert (stringp val) () "Non-string ~S in ~S.~S" val rname aname)))
                      ((eq atype 'cl:integer)
                       (if (null val)
                           (assert (not no-nulls) () "Null int on no-nulls ~S.~S" rname aname)
                           (assert (integerp val) () "Non-integer ~S in ~S.~S" val rname aname)))
                      ((eq atype 'cl:single-float)
                       (if (null val)
                           (assert (not no-nulls) () "Null float on no-nulls ~S.~S" rname aname)
                           (assert (typep val 'single-float) () "Non-single-float ~S in ~S.~S" val rname aname)))
                      ((eq atype 'cl:symbol)
                       (if (null val)
                           (assert (not no-nulls) () "Null symbol on no-nulls ~S.~S" rname aname)
                           (progn
                             (assert (and (consp val) (= (length val) 2)
                                          (stringp (first val)) (stringp (second val)))
                                     () "Malformed symbol tuple ~S in ~S.~S" val rname aname)
                             (assert (find-package (second val)) ()
                                     "Unknown package ~S in symbol tuple ~S" (second val) val)))))))
                (when (string-equal rname "%%$sdinfo")
                  (setq sdinfo-schema (first vals)))
                (when (string-equal rname "%%$areas")
                  (push vals areas-tuples))
                (when (string-equal rname "NH-FACT")
                  (let ((okind (nth 6 vals))
                        (status (nth 14 vals)))
                    (incf (gethash status fact-status-counts 0))
                    (when (string= status "active")
                      (incf (gethash okind fact-kind-counts 0)))))
                (incf (gethash rname tuples-by-rel 0))
                (incf tuple-count)))))))
    (assert sdinfo-schema () "Missing %%$sdinfo tuple")
    (assert areas-tuples () "Missing %%$areas tuple")
    (let ((*print-pretty* nil))
      (format t "ORACLE_OK domains=~D relations=~D indexes=~D entities=~D tuples=~D sdinfo=~S bool_t=~D bool_f=~D bool_null=~D active=~D retracted=~D~%"
              domain-count relation-count index-count entity-count tuple-count
              sdinfo-schema bool-true-count bool-false-count bool-null-count
              (gethash "active" fact-status-counts 0)
              (gethash "retracted" fact-status-counts 0)))))

(validate-dump (second sb-ext:*posix-argv*))
'''


SBCL_SCHEMA_SYNTAX_CHECK = r'''
(defpackage :scl (:use :cl) (:export :boolean :with-standard-io-environment))
(defpackage :sys (:use :cl) (:export :printing-random-object))
(defpackage :statice-model (:use :cl)
  (:export :with-database :with-transaction :terminate-database
           :make-domain :get-domain :make-relation :get-relation
           :make-attribute :get-attribute :make-group-index :make-index
           :make-clustered-tuple :set-to-null-value :the-null-value))
(defpackage :statice (:use :cl)
  (:export :define-schema :define-entity-type :set-of
           :with-database :with-transaction :for-each :count-entities*))
(defpackage :future-common-lisp (:use :cl))
(do-external-symbols (sym :cl) (export (list sym) :future-common-lisp))
(let ((*package* (find-package :cl-user))
      (*read-eval* nil)
      (forms 0))
  (with-open-file (in (second sb-ext:*posix-argv*) :direction :input)
    (loop for form = (read in nil :eof)
          until (eq form :eof) do
      (incf forms)
      ;; Execute package creation / in-package so subsequent symbols read in NH-GRAPH
      (when (and (consp form) (eq (first form) 'eval-when))
        (eval form))
      (when (and (consp form) (eq (first form) 'in-package))
        (setq *package* (find-package (second form))))))
  (format t "SCHEMA_READ_OK forms=~D package=~A~%" forms (package-name *package*)))
'''


SBCL_SIMPLE_BATCHES_CHECK = r'''
(let ((*read-eval* nil)
      (batches 0)
      (entities 0)
      (facts 0)
      (seen-fact nil)
      (max-batch 0))
  (with-open-file (in (second sb-ext:*posix-argv*) :direction :input)
    (loop for batch = (read in nil :eof)
          until (eq batch :eof) do
      (assert (and (consp batch) (<= (length batch) 100)))
      (incf batches)
      (setq max-batch (max max-batch (length batch)))
      (dolist (row batch)
        (assert (and (consp row) (= (length row) 5)))
        (assert (every #'stringp row))
        (cond
          ((string= (first row) "entity")
           (assert (not seen-fact) () "Entity appeared after fact")
           (incf entities))
          ((string= (first row) "fact")
           (setq seen-fact t)
           (incf facts))
          (t (error "Unknown row kind ~S" (first row)))))))
  (format t "SIMPLE_BATCHES_OK batches=~D max_batch=~D entities=~D facts=~D~%"
          batches max-batch entities facts))
'''


SBCL_BATCHED_LOADER_EXEC_TEST = r'''
(defpackage :scl (:use :cl) (:export :boolean :with-standard-io-environment))
(defpackage :sys (:use :cl) (:export :printing-random-object))
(defpackage :lisp (:use)
  (:import-from :cl :string :integer :single-float :double-float :symbol :nil :t)
  (:export :string :integer :single-float :double-float :symbol :nil :t))
(defpackage :future-common-lisp (:use :cl))
(do-external-symbols (sym :cl) (export (list sym) :future-common-lisp))

(defpackage :statice-model (:use :cl)
  (:export :with-database :with-transaction :terminate-database
           :make-domain :get-domain :make-relation :get-relation
           :make-attribute :get-attribute :make-group-index :make-index
           :make-clustered-tuple :set-to-null-value :the-null-value))
(defpackage :statice (:use :cl)
  (:export :define-schema :define-entity-type :set-of
           :with-database :with-transaction :for-each :count-entities*))

(in-package :scl)
(defmacro with-standard-io-environment (&body body)
  `(let ((*package* (find-package :cl-user)) (*read-eval* nil)) ,@body))

(in-package :sys)
(defmacro printing-random-object ((obj stream &rest flags) &body body)
  (declare (ignore obj flags))
  `(progn (write-string "#<" ,stream) ,@body (write-string ">" ,stream)))

(in-package :statice-model)
(defvar *domains* (make-hash-table :test #'equalp))
(defvar *relations* (make-hash-table :test #'equalp))
(defvar *entity-seq* 0)
(defvar *null-sets* 0)
(defvar *terminated* nil)
(defmacro with-database ((var portal &key create-p if-exists flavor) &body body)
  (declare (ignore portal create-p if-exists flavor))
  `(let ((,var :mock-db)) ,@body))
(defmacro with-transaction (() &body body) `(progn ,@body))
(defun terminate-database (portal) (declare (ignore portal)) (setq *terminated* t))
(defun make-domain (name parents &key area domain-index-p)
  (declare (ignore parents area domain-index-p))
  (setf (gethash name *domains*) (list :dom name)))
(defun get-domain (name) (or (gethash name *domains*) (error "missing dom ~S" name)))
(defun make-relation (name &key area relation-index-p)
  (declare (ignore area relation-index-p))
  (setf (gethash name *relations*) (list :rel name (make-hash-table :test #'equalp))))
(defun get-relation (name) (or (gethash name *relations*) (error "missing rel ~S" name)))
(defun make-attribute (rel name type &key unique-p surrogate-p delete-nullifies no-nulls)
  (declare (ignore unique-p surrogate-p delete-nullifies no-nulls))
  (setf (gethash name (third rel)) (list :att name type)))
(defun get-attribute (rel name) (or (gethash name (third rel)) (error "missing att ~S" name)))
(defun attribute-handle-type (att) (third att))
(defun make-group-index (att) (declare (ignore att)) t)
(defun make-index (atts &key unique-p case-sensitive) (declare (ignore atts unique-p case-sensitive)) t)
(defun recreate-entity (dom u1 u2 u3 &key cluster)
  (declare (ignore u1 u2 u3 cluster))
  (assert dom)
  (list :eh (incf *entity-seq*) (second dom)))
(defun unformat-data (type val table)
  (cond
    ((and (consp type) (eq (first type) :dom))
     (if (or (null val) (eql val 0))
         (values nil nil)
         (multiple-value-bind (eh found) (gethash val table)
           (assert found () "Missing RID ~S" val)
           (values eh nil))))
    ((eq type 'scl:boolean)
     (if (eq val 'the-null-value) (values nil t) (values val nil)))
    ((eq type 'cl:symbol)
     (if (null val) (values nil t) (values (intern (first val) (find-package (second val))) nil)))
    (t (if (null val) (values nil t) (values val nil)))))
(defun make-clustered-tuple (rel cluster &rest av)
  (declare (ignore cluster))
  (assert (and rel (evenp (length av))))
  (list :tuple (second rel)))
(defun set-to-null-value (rship att)
  (declare (ignore rship att))
  (incf *null-sets*)
  t)

(in-package :statice)
(defmacro define-schema (name types) (declare (ignore name types)) nil)
(defmacro define-entity-type (name parents attrs &rest opts)
  (declare (ignore parents attrs opts))
  `(defclass ,name () ()))
(defmacro with-database ((var portal) &body body)
  (declare (ignore portal))
  `(let ((,var :mock-db)) ,@body))
(defmacro with-transaction (() &body body) `(progn ,@body))
(defmacro for-each (clauses &body body) (declare (ignore clauses body)) nil)
(defun count-entities* (type) (declare (ignore type)) 0)

(in-package :cl-user)
(let ((schema-path (second sb-ext:*posix-argv*))
      (dump-path (third sb-ext:*posix-argv*)))
  (load schema-path)
  (let* ((loader (find-symbol "LOAD-NATIVE-DUMP-BATCHED" "NH-GRAPH"))
         (res (funcall loader :mock-portal dump-path :if-exists :create :batch-size 4 :progress-every 0))
         (*print-pretty* nil))
    (assert statice-model::*terminated*)
    (format t "BATCHED_LOADER_OK res=~S null_sets=~D~%" res statice-model::*null-sets*)))
'''


def run_sbcl(script: str, *target_paths: Path) -> str:
    res = subprocess.run(
        ["sbcl", "--script", "/dev/stdin", *(str(p) for p in target_paths)],
        input=script,
        text=True,
        capture_output=True,
        check=False,
    )
    if res.returncode != 0:
        raise AssertionError(
            f"SBCL failed (rc={res.returncode}) on {target_paths}:\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
        )
    return res.stdout.strip()


def make_synthetic_graph(path: Path) -> None:
    """Build a synthetic Cartulary graph.jsonl exercising all edge cases."""
    rows = [
        {
            "record": "cluster",
            "id": "synth-1",
            "prefix": "sy",
            "layer_kind": "general",
            "gate_status": "draft",
            "description": "Synthetic test cluster \u2014 verifies quotes \"q\" and backslash \\ and ASCII.",
            "version": 7,
            "last_commit": "commit-001",
            "parent_revision": None,
            "created_at": "2026-12-09T00:00:00Z",
            "imports": ["base-core"],
        },
        {
            "record": "schema-card",
            "cluster": "synth-1",
            "type": "creature",
            "meta_kind": "concept",
            "parent_type": None,
            "updated_at": "2026-12-09T00:00:01Z",
            "expected_predicates": ["hp", "deals-attack"],
        },
        {
            "record": "schema-card",
            "cluster": "synth-1",
            "type": "dragon",
            "meta_kind": "concept",
            "parent_type": "creature",
            "updated_at": "2026-12-09T00:00:01Z",
            "expected_predicates": ["breathes"],
        },
        {
            "record": "predicate-def",
            "cluster": "synth-1",
            "slug": "hp",
            "value_kind": "literal",
            "cardinality": "single",
            "description": "Hit points.",
            "inverse": None,
        },
        {
            "record": "predicate-def",
            "cluster": "synth-1",
            "slug": "deals-attack",
            "value_kind": "entity",
            "cardinality": "multi",
            "description": "Attack dealt.",
            "inverse": "dealt-by",
        },
        {
            "record": "source-anchor",
            "cluster": "synth-1",
            "id": "anc-1",
            "anchor_key": "mon.h:RED_DRAGON",
            "kind": "package-symbol",
            "locator": "include/mon.h#RED_DRAGON",
            "title": "Red Dragon",
            "coverage_status": "cataloged",
            "scope_rationale": None,
        },
        {
            "record": "source-anchor",
            "cluster": "synth-1",
            "id": "anc-2",
            "anchor_key": "util.c",
            "kind": "source-file",
            "locator": "src/util.c",
            "title": "Utility",
            "coverage_status": "out-of-scope",
            "scope_rationale": "Build helper only.",
        },
        {
            "record": "entity",
            "cluster": "synth-1",
            "qid": "synth-1#red-dragon",
            "slug": "red-dragon",
            "canonical_name": "Wyrm",
            "type": "dragon",
            "meta_kind": "concept",
            "summary": "Fire-breathing \u2014 red dragon.",
            "aliases": ["PM_RED_DRAGON", "wyrm"],
            "is_stub": False,
            "created_at": "2026-12-09T00:00:02Z",
            "created_by": "test",
        },
        {
            "record": "entity",
            "cluster": "synth-1",
            "qid": "synth-1#wyrm-role",
            "slug": "wyrm-role",
            "canonical_name": "Wyrm",  # intentional duplicate canonical_name
            "type": "creature",
            "meta_kind": "concept",
            "summary": "Duplicate canonical name witness.",
            "aliases": ["wyrm"],  # intentional shared alias
            "is_stub": False,
            "created_at": "2026-12-09T00:00:02Z",
            "created_by": "test",
        },
        # Fact 1: entity ref + anchor batch
        {
            "record": "fact",
            "cluster": "synth-1",
            "id": "fact-1",
            "subject": "synth-1#red-dragon",
            "predicate": "deals-attack",
            "object": {"entity": "synth-1#wyrm-role"},
            "status": "active",
            "confidence": 1.0,
            "source_ref": "mon.h",
            "asserted_by": "test",
            "created_at": "2026-12-09T00:00:03Z",
            "retracted_at": None,
            "retraction_cause": None,
            "anchor_ids": ["anc-1"],
        },
        # Fact 2: integer literal
        {
            "record": "fact",
            "cluster": "synth-1",
            "id": "fact-2",
            "subject": "synth-1#red-dragon",
            "predicate": "hp",
            "object": {"literal": 42, "datatype": "integer"},
            "status": "active",
            "confidence": 0.99,
            "source_ref": "mon.h",
            "asserted_by": "test",
            "created_at": "2026-12-09T00:00:03Z",
            "retracted_at": None,
            "retraction_cause": None,
            "anchor_ids": ["anc-1"],
        },
        # Fact 3: boolean false literal + undeclared predicate
        {
            "record": "fact",
            "cluster": "synth-1",
            "id": "fact-3",
            "subject": "synth-1#red-dragon",
            "predicate": "undeclared-flag",
            "object": {"literal": False, "datatype": "boolean"},
            "status": "active",
            "confidence": 1.0,
            "source_ref": "mon.h",
            "asserted_by": "test",
            "created_at": "2026-12-09T00:00:03Z",
            "retracted_at": None,
            "retraction_cause": None,
            "anchor_ids": [],
        },
        # Fact 4: absent marker
        {
            "record": "fact",
            "cluster": "synth-1",
            "id": "fact-4",
            "subject": "synth-1#wyrm-role",
            "predicate": "deals-attack",
            "object": {"absent": True},
            "status": "active",
            "confidence": 1.0,
            "source_ref": "mon.h",
            "asserted_by": "test",
            "created_at": "2026-12-09T00:00:03Z",
            "retracted_at": None,
            "retraction_cause": None,
            "anchor_ids": [],
        },
        # Fact 5: retracted string literal with quotes/backslash/em-dash
        {
            "record": "fact",
            "cluster": "synth-1",
            "id": "fact-5",
            "subject": "synth-1#red-dragon",
            "predicate": "note",
            "object": {"literal": 'Old "quoted" \\ note \u2014 superseded.', "datatype": "string"},
            "status": "retracted",
            "confidence": 1.0,
            "source_ref": "mon.h",
            "asserted_by": "test",
            "created_at": "2026-12-09T00:00:03Z",
            "retracted_at": "2026-12-09T01:00:00Z",
            "retraction_cause": "fact-5",
            "anchor_ids": [],
        },
        # Justifications: fact-1..4 simple 1:1, fact-5 complex with rule + antecedent!
        {
            "record": "justification",
            "id": "just-1",
            "fact_id": "fact-1",
            "support": "source",
            "rule_name": None,
            "detail": None,
            "antecedents": [],
            "created_at": "2026-12-09T00:00:03Z",
        },
        {
            "record": "justification",
            "id": "just-2",
            "fact_id": "fact-2",
            "support": "source",
            "rule_name": None,
            "detail": None,
            "antecedents": [],
            "created_at": "2026-12-09T00:00:03Z",
        },
        {
            "record": "justification",
            "id": "just-3",
            "fact_id": "fact-3",
            "support": "source",
            "rule_name": None,
            "detail": None,
            "antecedents": [],
            "created_at": "2026-12-09T00:00:03Z",
        },
        {
            "record": "justification",
            "id": "just-4",
            "fact_id": "fact-4",
            "support": "source",
            "rule_name": None,
            "detail": None,
            "antecedents": [],
            "created_at": "2026-12-09T00:00:03Z",
        },
        {
            "record": "justification",
            "id": "just-5",
            "fact_id": "fact-5",
            "support": "derived",
            "rule_name": "supersede-rule",
            "detail": "Derived witness",
            "antecedents": ["fact-1"],
            "created_at": "2026-12-09T00:00:03Z",
        },
    ]
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


class TestExportCartularyStatice(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = load_exporter()
        cls.has_sbcl = shutil.which("sbcl") is not None

    def test_synthetic_auto_mode_and_sbcl_oracle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = tmp_path / "synth.jsonl"
            out = tmp_path / "out"
            batches = out / "simple-batches.lisp"
            make_synthetic_graph(inp)

            manifest = self.mod.export_cartulary_to_statice(
                inp,
                out,
                dump_name="synth.dump",
                simple_batches_path=batches,
                simple_batch_size=2,
            )

            ec = manifest["exported_counts"]
            self.assertEqual(ec["clusters"], 1)
            self.assertEqual(ec["cluster_imports"], 1)
            self.assertEqual(ec["schema_cards"], 2)
            self.assertEqual(ec["predicate_defs_declared"], 2)
            self.assertEqual(ec["predicate_defs_undeclared_used"], 2)  # undeclared-flag, note
            self.assertEqual(ec["predicate_defs_total"], 4)
            self.assertEqual(ec["source_anchors"], 2)
            self.assertEqual(ec["anchor_batches"], 1)
            self.assertEqual(ec["anchor_batch_links"], 1)
            self.assertEqual(ec["raw_fact_anchor_links_deduplicated"], 2)
            self.assertEqual(ec["entities"], 2)
            self.assertEqual(ec["entity_aliases"], 3)
            self.assertEqual(ec["duplicate_canonical_name_groups"], 1)
            self.assertEqual(ec["facts_active"], 4)
            self.assertEqual(ec["facts_retracted"], 1)
            # In auto mode: 4 simple justifications inlined, 1 complex (just-5) materialized as entity!
            oh = manifest["optional_history_accounting"]
            self.assertEqual(oh["justifications_inlined_losslessly_on_facts"], 4)
            self.assertEqual(oh["justifications_materialized_as_entities"], 1)
            self.assertEqual(ec["justification_antecedents"], 1)
            # Character normalization counted once (not double-counted by simple_batches)
            self.assertEqual(manifest["character_normalization"]["replacements"], {"U+2014->--": 3})

            # Strict 7-bit printable ASCII on every emitted Lisp artifact
            for fname in ("nethack-ontology-schema.lisp", "synth.dump", "simple-batches.lisp"):
                raw = (out / fname).read_bytes()
                self.assertTrue(all(b == 10 or 32 <= b <= 126 for b in raw), f"Non-ASCII byte in {fname}")

            # Determinism check: re-exporting yields byte-identical SHA-256
            out2 = tmp_path / "out2"
            m2 = self.mod.export_cartulary_to_statice(inp, out2, dump_name="synth.dump")
            self.assertEqual(
                manifest["artifacts"]["statice_dump"]["sha256"],
                m2["artifacts"]["statice_dump"]["sha256"],
            )

            if self.has_sbcl:
                oracle_out = run_sbcl(SBCL_DUMP_ORACLE, out / "synth.dump")
                self.assertIn("ORACLE_OK", oracle_out)
                self.assertIn("active=4 retracted=1", oracle_out)
                self.assertIn("bool_null=4", oracle_out)  # 4 of 5 facts have null object-boolean
                schema_out = run_sbcl(SBCL_SCHEMA_SYNTAX_CHECK, out / "nethack-ontology-schema.lisp")
                self.assertIn("SCHEMA_READ_OK", schema_out)
                exec_out = run_sbcl(
                    SBCL_BATCHED_LOADER_EXEC_TEST,
                    out / "nethack-ontology-schema.lisp",
                    out / "synth.dump",
                )
                self.assertIn("BATCHED_LOADER_OK", exec_out)
                self.assertIn(":DOMAINS 8 :RELATIONS 15 :INDEXES 16 :ENTITIES 18", exec_out)
                batch_out = run_sbcl(SBCL_SIMPLE_BATCHES_CHECK, batches)
                self.assertIn("SIMPLE_BATCHES_OK batches=4 max_batch=2 entities=2 facts=5", batch_out)

    def test_synthetic_history_modes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = tmp_path / "synth.jsonl"
            make_synthetic_graph(inp)

            # active-only + omit justifications
            m_active = self.mod.export_cartulary_to_statice(
                inp, tmp_path / "active", include_retracted=False, justifications_mode="omit"
            )
            self.assertEqual(m_active["exported_counts"]["facts_total"], 4)
            self.assertEqual(m_active["optional_history_accounting"]["retracted_facts_excluded"], 1)
            self.assertEqual(m_active["optional_history_accounting"]["justifications_omitted"], 4)
            self.assertEqual(m_active["optional_history_accounting"]["justifications_excluded_with_filtered_facts"], 1)

            # entity mode materializes all 5 justifications as NH-JUSTIFICATION entities
            m_ent = self.mod.export_cartulary_to_statice(
                inp, tmp_path / "ent", include_retracted=True, justifications_mode="entity"
            )
            self.assertEqual(m_ent["exported_counts"]["justifications_as_entities"], 5)
            self.assertEqual(m_ent["optional_history_accounting"]["justifications_inlined_losslessly_on_facts"], 0)
            if self.has_sbcl:
                oracle_out = run_sbcl(SBCL_DUMP_ORACLE, tmp_path / "ent" / "nethack-ontology-full.dump")
                self.assertIn("ORACLE_OK", oracle_out)

            # inline mode rejects non-trivial justification honestly
            with self.assertRaises(ValueError):
                self.mod.export_cartulary_to_statice(
                    inp, tmp_path / "bad", include_retracted=True, justifications_mode="inline"
                )

    def test_live_guest_dump_accepted_by_same_sbcl_oracle(self) -> None:
        """Verify our SBCL Statice-466 oracle accepts the real Open Genera 8.5 guest dump."""
        if not (self.has_sbcl and LIVE_GUEST_DUMP.exists()):
            self.skipTest("SBCL or live guest dragon-native-dump.lisp unavailable")
        oracle_out = run_sbcl(SBCL_DUMP_ORACLE, LIVE_GUEST_DUMP)
        self.assertIn("ORACLE_OK", oracle_out)
        self.assertIn("domains=2", oracle_out)
        self.assertIn('sdinfo=("NETHACK-GRAPH" "STATICE-USER")', oracle_out)

    def test_real_32mb_nethack_snapshot_full_and_sbcl_oracle(self) -> None:
        if not REAL_SNAPSHOT.exists():
            self.skipTest("Pinned 32MB Cartulary snapshot not present locally")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            batches = out / "simple-batches.lisp"
            manifest = self.mod.export_cartulary_to_statice(
                REAL_SNAPSHOT,
                out,
                simple_batches_path=batches,
            )
            ec = manifest["exported_counts"]
            self.assertEqual(ec["clusters"], 1)
            self.assertEqual(ec["schema_cards"], 32)
            self.assertEqual(ec["predicate_defs_total"], 206)
            self.assertEqual(ec["predicate_defs_declared"], 75)
            self.assertEqual(ec["predicate_defs_undeclared_used"], 131)
            self.assertEqual(ec["source_anchors"], 1572)
            self.assertEqual(ec["anchor_batches"], 21)
            self.assertEqual(ec["anchor_batch_links"], 1508)
            self.assertEqual(ec["raw_fact_anchor_links_deduplicated"], 159250)
            self.assertEqual(ec["entities"], 1764)
            self.assertEqual(ec["entity_aliases"], 2228)
            self.assertEqual(ec["duplicate_canonical_name_groups"], 17)
            self.assertEqual(ec["facts_total"], 36201)
            self.assertEqual(ec["facts_active"], 36175)
            self.assertEqual(
                ec["facts_active_by_kind"],
                {
                    "absent": 968,
                    "entity": 10063,
                    "literal:boolean": 5398,
                    "literal:integer": 6555,
                    "literal:string": 13191,
                },
            )
            self.assertEqual(ec["facts_retracted"], 26)
            self.assertEqual(
                ec["facts_retracted_by_kind"],
                {"absent": 2, "entity": 2, "literal:string": 22},
            )
            self.assertEqual(manifest["character_normalization"]["records_touched"], 95)
            self.assertEqual(manifest["character_normalization"]["replacements"], {"U+2014->--": 113})
            self.assertEqual(
                manifest["optional_history_accounting"]["justifications_inlined_losslessly_on_facts"],
                36201,
            )

            if self.has_sbcl:
                oracle_out = run_sbcl(SBCL_DUMP_ORACLE, out / "nethack-ontology-full.dump")
                self.assertIn("ORACLE_OK", oracle_out)
                self.assertIn("domains=8 relations=15 indexes=16 entities=39797 tuples=43634", oracle_out)
                self.assertIn("active=36175 retracted=26", oracle_out)
                schema_out = run_sbcl(SBCL_SCHEMA_SYNTAX_CHECK, out / "nethack-ontology-schema.lisp")
                self.assertIn("SCHEMA_READ_OK", schema_out)
                batch_out = run_sbcl(SBCL_SIMPLE_BATCHES_CHECK, batches)
                self.assertIn("SIMPLE_BATCHES_OK batches=381 max_batch=100 entities=1764 facts=36201", batch_out)


if __name__ == "__main__":
    unittest.main()
