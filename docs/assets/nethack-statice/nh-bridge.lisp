;;; -*- Mode: Joshua; Syntax: Joshua; Package: NH-PROOF; Base: 10 -*-
(in-package "NH-PROOF")

(define-predicate nh-grants (equipment property))
(define-predicate nh-blocks (property attack))
(define-predicate nh-via (equipment property attack))

(defrule protection-through-property (:backward)
  if [and [nh-grants ?item ?property]
          [nh-blocks ?property ?attack]]
  then [nh-via ?item ?property ?attack])

(defun graph-name (qid)
  (let ((separator (position #\# qid)))
    (intern (string-upcase (subseq qid (1+ separator))) "KEYWORD")))

(defun install-committed-edges (edges)
  (loop for (subject relation object) in edges
        for predicate = (cond ((string-equal relation "grants-intrinsic") 'nh-grants)
                              ((string-equal relation "blocks-attack") 'nh-blocks))
        when predicate count
          (progn
            (tell (make-predication
                    (list predicate (graph-name subject) (graph-name object))))
            t)))

(defun proofs (item property attack backward-p)
  (let ((answers 0))
    (ask (make-predication (list 'nh-via item property attack))
         #'(lambda (evidence) (declare (ignore evidence)) (incf answers))
         :do-backward-rules backward-p :do-questions nil)
    answers))
