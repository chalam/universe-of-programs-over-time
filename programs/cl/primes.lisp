(defun print-primes (n)
  (let ((composite (make-array (1+ n) :element-type 'bit :initial-element 0)))
    (loop for i from 2 to n
          when (zerop (aref composite i))
            do (format t "~D~%" i)
               (loop for j from (* 2 i) to n by i
                     do (setf (aref composite j) 1)))))

(print-primes (read))
