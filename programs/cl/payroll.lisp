(defvar *dept* nil)
(defvar *dept-total* 0)
(defvar *grand-total* 0)

(defun finish-dept ()
  (when *dept*
    (format t "DEPT ~D TOTAL ~10,2F~%" *dept* (/ *dept-total* 100d0))
    (incf *grand-total* *dept-total*)
    (setf *dept-total* 0)))

(defun gross-pay (hours rate)
  (* rate (+ hours (/ (max 0 (- hours 40)) 2))))

(loop repeat (read)
      do (let* ((dept (read)) (name (read)) (hours (read)) (rate (read))
                (gross (gross-pay hours rate)))
           (unless (eql dept *dept*)
             (finish-dept)
             (setf *dept* dept))
           (incf *dept-total* gross)
           (format t "~D ~10A ~3D ~10,2F~%" dept name hours (/ gross 100d0))))
(finish-dept)
(format t "GRAND TOTAL ~10,2F~%" (/ *grand-total* 100d0))
