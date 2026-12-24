(defvar *lines* '())
(defvar *previous* nil)
(defvar *can-undo* nil)

(defun check (condition)
  (unless condition (error "?")))

(defun check-range (first last)
  (check (<= 1 first last (length *lines*))))

(defun change (new-lines)
  (setf *previous* *lines*
        *lines* new-lines
        *can-undo* t))

(defun show (number)
  (format t "~D ~A~%" number (nth (1- number) *lines*)))

(defun append-lines (after)
  (let ((text (loop for line = (read-line)
                    until (string= line ".")
                    collect line)))
    (check (<= 0 after (length *lines*)))
    (change (append (subseq *lines* 0 after) text (nthcdr after *lines*)))))

(defun delete-lines (first last)
  (check-range first last)
  (change (append (subseq *lines* 0 (1- first)) (nthcdr last *lines*))))

(defun move-lines (first last target)
  (check-range first last)
  (check (or (< -1 target first) (<= last target (length *lines*))))
  (let ((block (subseq *lines* (1- first) last))
        (rest (append (subseq *lines* 0 (1- first)) (nthcdr last *lines*))))
    (when (>= target last)
      (decf target (length block)))
    (change (append (subseq rest 0 target) block (nthcdr target rest)))))

(defun substitute-text (number pattern)
  (check-range number number)
  (let* ((line (nth (1- number) *lines*))
         (middle (position #\/ pattern :start 1))
         (old (subseq pattern 1 middle))
         (new (subseq pattern (1+ middle) (position #\/ pattern :from-end t)))
         (start (search old line)))
    (check start)
    (change (append (subseq *lines* 0 (1- number))
                    (list (concatenate 'string (subseq line 0 start) new
                                       (subseq line (+ start (length old)))))
                    (nthcdr number *lines*)))))

(defun print-lines (first last)
  (check-range first last)
  (loop for number from first to last do (show number)))

(defun find-text (pattern)
  (let ((text (string-trim "/" pattern)))
    (loop for line in *lines*
          for number from 1
          when (search text line) do (show number))))

(defun undo ()
  (check *can-undo*)
  (change *previous*))

(defun execute (command)
  (with-input-from-string (in command :start (min 1 (length command)))
    (flet ((next () (read in)))
      (case (char command 0)
        (#\A (append-lines (next)))
        (#\D (delete-lines (next) (next)))
        (#\M (move-lines (next) (next) (next)))
        (#\S (substitute-text (next) (read-line in)))
        (#\P (print-lines (next) (next)))
        (#\F (find-text (subseq command 2)))
        (#\U (undo))
        (t (check nil))))))

(loop for command = (read-line)
      until (string= command "Q")
      do (handler-case (execute command)
           (error () (format t "?~%"))))
