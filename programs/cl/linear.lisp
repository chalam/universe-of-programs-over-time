(defun swap-rows (a i j)
  (dotimes (k (array-dimension a 1))
    (rotatef (aref a i k) (aref a j k))))

(defun find-pivot (a k)
  (let ((pivot k))
    (loop for i from (1+ k) below (array-dimension a 0)
          when (> (abs (aref a i k)) (abs (aref a pivot k)))
            do (setf pivot i))
    pivot))

(defun solve (a)
  "Return the solution vector of the augmented matrix A, or NIL if singular."
  (let* ((n (array-dimension a 0))
         (x (make-array n)))
    (dotimes (k n)
      (swap-rows a k (find-pivot a k))
      (when (< (abs (aref a k k)) 1d-4)
        (return-from solve nil))
      (loop for i from (1+ k) below n
            for factor = (/ (aref a i k) (aref a k k))
            do (loop for j from k to n
                     do (decf (aref a i j) (* factor (aref a k j))))))
    (loop for i from (1- n) downto 0
          do (setf (aref x i)
                   (/ (- (aref a i n)
                         (loop for j from (1+ i) below n
                               sum (* (aref a i j) (aref x j))))
                      (aref a i i))))
    x))

(setf *read-default-float-format* 'double-float)
(let* ((n (read))
       (a (make-array (list n (1+ n)))))
  (dotimes (i n)
    (dotimes (j (1+ n))
      (setf (aref a i j) (read))))
  (let ((x (solve a)))
    (if x
        (dotimes (i n)
          (format t "X ~D = ~,3F~%" (1+ i) (aref x i)))
        (format t "SINGULAR~%"))))
