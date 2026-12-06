(require :asdf)
(require :sb-cltl2)
(handler-case
    (progn
      (asdf:load-asd (truename "/source/tao-compat.asd"))
      (asdf:operate 'asdf:load-op (asdf:find-component :tao-compat "tao-f")))
  (error (condition)
    (format *error-output* "~&Could not load the TAO profile: ~A~%" condition)
    (sb-ext:exit :code 1)))
(format t "~&TAO compatibility functions loaded through tao-f on ~A ~A.~%"
        (lisp-implementation-type) (lisp-implementation-version))
