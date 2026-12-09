;;; -*- Mode: Lisp; Syntax: Common-Lisp; Package: Statice-User; Base: 10 -*-
(in-package "STATICE-USER")

(defun dragon-proof-edges (portal)
  (with-database (db portal)
    (with-transaction ()
      (let ((edges nil))
        (for-each ((fact nh-fact))
          (let ((relation (nh-fact-predicate fact)))
            (when (member relation '("grants-intrinsic" "blocks-attack") :test #'string-equal)
              (push (list (nh-fact-subject-qid fact) relation
                          (nh-fact-object-text fact))
                    edges))))
        edges))))
