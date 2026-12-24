(defun split-words (line)
  (loop with end = 0
        for start = (position #\Space line :start end :test #'char/=)
        while start
        do (setf end (or (position #\Space line :start start) (length line)))
        collect (subseq line start end)))

(defun before-p (a b)
  (if (= (cdr a) (cdr b))
      (string< (car a) (car b))
      (> (cdr a) (cdr b))))

(let ((counts (make-hash-table :test #'equal)))
  (loop repeat (parse-integer (read-line))
        do (dolist (word (split-words (read-line)))
             (incf (gethash word counts 0))))
  (let ((entries '()))
    (maphash (lambda (word n) (push (cons word n) entries)) counts)
    (format t "~:{~A ~D~%~}"
            (mapcar (lambda (e) (list (car e) (cdr e)))
                    (sort entries #'before-p)))))
