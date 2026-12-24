(let ((numbers (loop repeat (read) collect (read))))
  (format t "~{~D~%~}" (sort numbers #'<)))
