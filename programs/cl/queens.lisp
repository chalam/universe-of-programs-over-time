(defun safe-p (column placed)
  (loop for other in placed
        for distance from 1
        never (or (= other column)
                  (= (abs (- other column)) distance))))

(defun queens (row placed)
  "All ways to finish a board, given the columns PLACED so far, latest first."
  (if (> row 8)
      (list (reverse placed))
      (loop for column from 1 to 8
            when (safe-p column placed)
              append (queens (1+ row) (cons column placed)))))

(let ((solutions (queens 1 '())))
  (format t "~{~D~^ ~}~%~D SOLUTIONS~%" (first solutions) (length solutions)))
