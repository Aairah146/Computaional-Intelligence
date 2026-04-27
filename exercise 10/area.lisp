(defun area-of-circle ()
  (format t "Enter the radius: ")
  (let ((r (read)))
    (let ((area (* 3.14 r r)))
      (format t "Area of the circle is: ~f" area))))

(area-of-circle)
