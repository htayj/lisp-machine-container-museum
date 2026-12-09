(in-package "STATICE-USER")

(define-schema nethack-graph (nh-entity nh-fact))

(define-entity-type nh-entity ()
  ((qid string :unique t :inverse nh-entity-with-qid)
   (label string)
   (kind string)
   (summary string)))

(define-entity-type nh-fact ()
  ((subject-qid string)
   (predicate string)
   (object-text string)
   (source-ref string)))
