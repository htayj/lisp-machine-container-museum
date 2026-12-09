;;; -*- Mode: Joshua; Syntax: Joshua; Package: (nethack-joshua :use (joshua scl)); Base: 10; Lowercase: Yes -*-
;;;
;;; NetHack 5.0.0 dragon scale resistance and breath-counter inference fixture for Symbolics Joshua.
;;; Source graph snapshot: Cartulary cluster nethack-5 version 532 commit 01a25c64-da82-7235-af7f-2a52e975f3a1
;;; Pinned graph.jsonl (32031161 bytes) SHA-256: 0201e1d44f989f3c8bec745a216b0958d1b130750d949a1b81649a37bb3c45df
;;; Induced subgraph: 13 entities, 23 entity-valued facts (36 premises).

(defpackage nethack-joshua
  (:nicknames "NHJ")
  (:use "JOSHUA" "SCL"))

(in-package "NETHACK-JOSHUA")

;;; 1. Base ontology predicates (LTMS-backed so forward derivations carry
;;;    explicit truth-maintenance clauses for EXPLAIN, GRAPH-TMS-SUPPORT,
;;;    and non-monotonic UNJUSTIFY retraction).

(define-predicate nh-entity (entity kind label)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate blocks-attack (intrinsic attack)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate conveys-intrinsic (monster intrinsic)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate deals-attack (monster attack)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate equips-in-slot (item slot)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate grants-intrinsic (item intrinsic)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate made-of (item material)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate occupied-by (slot item)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate resistant-to (monster intrinsic)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate supertype (entity parent)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

;;; 2. Derived predicates: two forward RETE + LTMS predicates and two
;;;    demand-driven backward goal-chaining predicates.

(define-predicate armor-blocks-attack (armor attack)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate counters-dragon-breath (armor dragon)
  (no-variables-in-data-mixin ltms:ltms-predicate-model))

(define-predicate universal-dragon-armor (armor)
  (no-variables-in-data-mixin default-predicate-model))

(define-predicate corpse-blocks-own-breath (dragon attack)
  (no-variables-in-data-mixin default-predicate-model))

;;; 3. Forward RETE join rules (populate LTMS justification clauses).

(defrule armor-intrinsic-defense (:forward)
  IF [and [grants-intrinsic ?armor ?intrinsic]
          [blocks-attack ?intrinsic ?attack]]
  THEN [armor-blocks-attack ?armor ?attack])

(defrule suit-counters-dragon (:forward)
  IF [and [equips-in-slot ?armor slot-suit]
          [armor-blocks-attack ?armor ?attack]
          [supertype ?dragon class-dragon]
          [deals-attack ?dragon ?attack]]
  THEN [counters-dragon-breath ?armor ?dragon])

;;; 4. Backward goal-driven rules (derived on ASK, not stored in database).

(defrule universal-dragon-suit (:backward)
  IF [and [counters-dragon-breath ?armor red-dragon]
          [counters-dragon-breath ?armor silver-dragon]]
  THEN [universal-dragon-armor ?armor])

(defrule edible-dragon-self-defense (:backward)
  IF [and [supertype ?dragon class-dragon]
          [deals-attack ?dragon ?attack]
          [conveys-intrinsic ?dragon ?intrinsic]
          [blocks-attack ?intrinsic ?attack]]
  THEN [corpse-blocks-own-breath ?dragon ?attack])

;;; 5. Pinned Cartulary nethack-5 subgraph assertion.

(defparameter *nethack-dragon-entity-rows*
  '(
    (attack-cold attack-type "Cold Attack")
    (attack-fire attack-type "Fire Attack")
    (class-dragon monster-class "Dragon Class")
    (cold-resistance intrinsic "Cold Resistance")
    (fire-resistance intrinsic "Fire Resistance")
    (mat-dragon-hide material "Dragon Hide (Material)")
    (red-dragon monster "Red Dragon")
    (red-dragon-scale-mail item "Red Dragon Scale Mail")
    (red-dragon-scales item "Red Dragon Scales")
    (reflection intrinsic "Reflection")
    (silver-dragon monster "Silver Dragon")
    (silver-dragon-scales item "Silver Dragon Scales")
    (slot-suit equipment-slot "Body Armor (Suit) Equipment Slot")
    ))

(defun assert-nethack-dragon-graph (&key (clear-database t))
  (when clear-database
    (clear t nil))
  (tell [nh-entity attack-cold attack-type "Cold Attack"] :justification :premise)
  (tell [nh-entity attack-fire attack-type "Fire Attack"] :justification :premise)
  (tell [nh-entity class-dragon monster-class "Dragon Class"] :justification :premise)
  (tell [nh-entity cold-resistance intrinsic "Cold Resistance"] :justification :premise)
  (tell [nh-entity fire-resistance intrinsic "Fire Resistance"] :justification :premise)
  (tell [nh-entity mat-dragon-hide material "Dragon Hide (Material)"] :justification :premise)
  (tell [nh-entity red-dragon monster "Red Dragon"] :justification :premise)
  (tell [nh-entity red-dragon-scale-mail item "Red Dragon Scale Mail"] :justification :premise)
  (tell [nh-entity red-dragon-scales item "Red Dragon Scales"] :justification :premise)
  (tell [nh-entity reflection intrinsic "Reflection"] :justification :premise)
  (tell [nh-entity silver-dragon monster "Silver Dragon"] :justification :premise)
  (tell [nh-entity silver-dragon-scales item "Silver Dragon Scales"] :justification :premise)
  (tell [nh-entity slot-suit equipment-slot "Body Armor (Suit) Equipment Slot"] :justification :premise)
  (tell [blocks-attack fire-resistance attack-fire] :justification :premise)
  (tell [blocks-attack cold-resistance attack-cold] :justification :premise)
  (tell [blocks-attack reflection attack-fire] :justification :premise)
  (tell [blocks-attack reflection attack-cold] :justification :premise)
  (tell [supertype red-dragon class-dragon] :justification :premise)
  (tell [deals-attack red-dragon attack-fire] :justification :premise)
  (tell [resistant-to red-dragon fire-resistance] :justification :premise)
  (tell [conveys-intrinsic red-dragon fire-resistance] :justification :premise)
  (tell [supertype silver-dragon class-dragon] :justification :premise)
  (tell [deals-attack silver-dragon attack-cold] :justification :premise)
  (tell [resistant-to silver-dragon cold-resistance] :justification :premise)
  (tell [made-of red-dragon-scale-mail mat-dragon-hide] :justification :premise)
  (tell [grants-intrinsic red-dragon-scale-mail fire-resistance] :justification :premise)
  (tell [made-of silver-dragon-scales mat-dragon-hide] :justification :premise)
  (tell [grants-intrinsic silver-dragon-scales reflection] :justification :premise)
  (tell [made-of red-dragon-scales mat-dragon-hide] :justification :premise)
  (tell [grants-intrinsic red-dragon-scales fire-resistance] :justification :premise)
  (tell [occupied-by slot-suit red-dragon-scale-mail] :justification :premise)
  (tell [occupied-by slot-suit red-dragon-scales] :justification :premise)
  (tell [occupied-by slot-suit silver-dragon-scales] :justification :premise)
  (tell [equips-in-slot red-dragon-scale-mail slot-suit] :justification :premise)
  (tell [equips-in-slot red-dragon-scales slot-suit] :justification :premise)
  (tell [equips-in-slot silver-dragon-scales slot-suit] :justification :premise)
  (list :premises 36
        :armor-blocks (length (query-armor-blocks-attack))
        :dragon-counters (length (query-counters-dragon))))

;;; 6. Deterministic query, canonical-lookup, explanation, and negative-control helpers.

(defun sort-symbol-pairs (pairs)
  (sort (copy-list pairs)
        #'(lambda (a b)
            (or (string-lessp (symbol-name (first a)) (symbol-name (first b)))
                (and (string-equal (symbol-name (first a)) (symbol-name (first b)))
                     (string-lessp (symbol-name (second a)) (symbol-name (second b))))))))

(defun canonical-belief (pattern)
  (let ((found nil))
    (ask pattern
         #'(lambda (derivation)
             (let ((db-pred (ask-database-predication derivation)))
               (when (predicationp db-pred)
                 (setq found db-pred))))
         :do-backward-rules nil
         :do-questions nil)
    found))

(defun query-armor-blocks-attack ()
  (let ((acc nil))
    (ask [armor-blocks-attack ?armor ?attack]
         #'(lambda (ignore)
             (ignore ignore)
             (pushnew (list ?armor ?attack) acc :test #'equal)))
    (sort-symbol-pairs acc)))

(defun query-counters-dragon (&optional dragon)
  (let ((acc nil))
    (ask [counters-dragon-breath ?armor ?dragon]
         #'(lambda (ignore)
             (ignore ignore)
             (if dragon
                 (when (eq ?dragon dragon)
                   (pushnew ?armor acc :test #'eq))
                 (pushnew (list ?armor ?dragon) acc :test #'equal))))
    (if dragon
        (sort acc #'string-lessp :key #'symbol-name)
        (sort-symbol-pairs acc))))

(defun query-universal-dragon-armor (&key (do-backward-rules t))
  (let ((acc nil))
    (ask [universal-dragon-armor ?armor]
         #'(lambda (ignore)
             (ignore ignore)
             (pushnew ?armor acc :test #'eq))
         :do-backward-rules do-backward-rules)
    (sort acc #'string-lessp :key #'symbol-name)))

(defun query-edible-dragon-self-defense ()
  (let ((acc nil))
    (ask [corpse-blocks-own-breath ?dragon ?attack]
         #'(lambda (ignore)
             (ignore ignore)
             (pushnew (list ?dragon ?attack) acc :test #'equal)))
    (sort-symbol-pairs acc)))

(defun belief-holds-p (pattern &key (do-backward-rules t))
  (let ((matched nil))
    (ask pattern
         #'(lambda (ignore)
             (ignore ignore)
             (setq matched t))
         :do-backward-rules do-backward-rules
         :do-questions nil)
    matched))

(defun justification-tree (predication &optional (depth 3))
  (when (and (predicationp predication) (> depth 0))
    (let ((just (current-justification predication)))
      (if (null just)
          (list (predication-statement predication) :unjustified)
          (multiple-value-bind (mnemonic supportee true-sup false-sup unknown-sup)
              (destructure-justification just)
            (ignore supportee)
            (let ((children (append true-sup false-sup unknown-sup)))
              (if (or (null children) (<= depth 1))
                  (list (predication-statement predication) mnemonic)
                  (list (predication-statement predication)
                        mnemonic
                        (mapcar #'(lambda (child)
                                    (justification-tree child (1- depth)))
                                children)))))))))

(defun explain-silver-dragon-counter (&optional (depth 3) (stream *standard-output*))
  (let ((belief (canonical-belief [counters-dragon-breath silver-dragon-scales silver-dragon])))
    (when belief
      (explain belief depth stream)
      belief)))

(defun graph-silver-dragon-support ()
  (let ((belief (canonical-belief [counters-dragon-breath silver-dragon-scales silver-dragon])))
    (when belief
      (graph-tms-support belief)
      belief)))

(defun verify-nethack-dragon-inference (&optional report-pathname)
  (let* ((load-summary (assert-nethack-dragon-graph :clear-database t))
         (armor-blocks (query-armor-blocks-attack))
         (vs-red (query-counters-dragon 'red-dragon))
         (vs-silver (query-counters-dragon 'silver-dragon))
         (universal-data-only (query-universal-dragon-armor :do-backward-rules nil))
         (universal-backward (query-universal-dragon-armor :do-backward-rules t))
         (edible-defense (query-edible-dragon-self-defense))
         (neg-red-scales-cold (belief-holds-p [armor-blocks-attack red-dragon-scales attack-cold]))
         (neg-red-mail-cold (belief-holds-p [armor-blocks-attack red-dragon-scale-mail attack-cold]))
         (neg-red-scales-silver (belief-holds-p [counters-dragon-breath red-dragon-scales silver-dragon]))
         (neg-silver-corpse (belief-holds-p [corpse-blocks-own-breath silver-dragon attack-cold]))
         (silver-belief (canonical-belief [counters-dragon-breath silver-dragon-scales silver-dragon]))
         (proof-tree (justification-tree silver-belief 3))
         (explanation-text
           (scl:condition-case (err)
               (with-output-to-string (s)
                 (explain-silver-dragon-counter 3 s))
             (error (format nil "STREAM-EXPLAIN-ERROR: ~A" err))))
         (refl-cold (canonical-belief [blocks-attack reflection attack-cold]))
         (after-unjustify-silver nil)
         (after-unjustify-red nil)
         (after-unjustify-universal nil)
         (after-retell-silver nil)
         (after-retell-universal nil))
    (unjustify refl-cold)
    (setq after-unjustify-silver (query-counters-dragon 'silver-dragon)
          after-unjustify-red (query-counters-dragon 'red-dragon)
          after-unjustify-universal (query-universal-dragon-armor :do-backward-rules t))
    (tell [blocks-attack reflection attack-cold] :justification :premise)
    (setq after-retell-silver (query-counters-dragon 'silver-dragon)
          after-retell-universal (query-universal-dragon-armor :do-backward-rules t))
    (let* ((ok (and (equal armor-blocks
                           '((red-dragon-scale-mail attack-fire)
                             (red-dragon-scales attack-fire)
                             (silver-dragon-scales attack-cold)
                             (silver-dragon-scales attack-fire)))
                    (equal vs-red '(red-dragon-scale-mail red-dragon-scales silver-dragon-scales))
                    (equal vs-silver '(silver-dragon-scales))
                    (null universal-data-only)
                    (equal universal-backward '(silver-dragon-scales))
                    (equal edible-defense '((red-dragon attack-fire)))
                    (null neg-red-scales-cold)
                    (null neg-red-mail-cold)
                    (null neg-red-scales-silver)
                    (null neg-silver-corpse)
                    (null after-unjustify-silver)
                    (equal after-unjustify-red
                           '(red-dragon-scale-mail red-dragon-scales silver-dragon-scales))
                    (null after-unjustify-universal)
                    (equal after-retell-silver '(silver-dragon-scales))
                    (equal after-retell-universal '(silver-dragon-scales))))
           (report
             (list :status (if ok :pass :fail)
                   :load-summary load-summary
                   :armor-blocks-attack armor-blocks
                   :counters-red-dragon vs-red
                   :counters-silver-dragon vs-silver
                   :universal-data-only universal-data-only
                   :universal-backward universal-backward
                   :edible-self-defense edible-defense
                   :negative-controls
                   (list :red-scales-cold neg-red-scales-cold
                         :red-mail-cold neg-red-mail-cold
                         :red-scales-silver-dragon neg-red-scales-silver
                         :silver-dragon-corpse-cold neg-silver-corpse)
                   :ltms-retraction
                   (list :after-unjustify-silver after-unjustify-silver
                         :after-unjustify-red after-unjustify-red
                         :after-unjustify-universal after-unjustify-universal
                         :after-retell-silver after-retell-silver
                         :after-retell-universal after-retell-universal)
                   :proof-tree proof-tree
                   :explanation explanation-text)))
      (when report-pathname
        (with-open-file (out report-pathname :direction :output :if-exists :new-version)
          (let ((*print-pretty* t)
                (*print-length* nil)
                (*print-level* nil))
            (prin1 report out)
            (terpri out))))
      report)))
