;;; -*- Mode: Lisp; Package: CL-USER; Syntax: Common-Lisp -*-
(defun start-museum-site ()
  (let ((site (neti:find-site-from-descriptor-file
               :museum :museum
               (fs:parse-pathname "DIS-EMB-HOST:/work/research/sys.sct/site/museum-namespace.text")
               "EXHIBIT")))
    (unless site (error "Could not load the MUSEUM site descriptor."))
    (neti:change-local-site-and-host site)))
