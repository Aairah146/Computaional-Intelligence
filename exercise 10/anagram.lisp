;; remove first occurrence of element
(defun remove-char (x lst)
  (cond ((null lst) nil)
        ((char-equal x (car lst)) (cdr lst))
        (t (cons (car lst) (remove-char x (cdr lst))))))

;; check anagram
(defun check-anagram (l1 l2)
  (cond ((and (null l1) (null l2)) t)
        ((or (null l1) (null l2)) nil)
        (t (check-anagram (cdr l1)
                          (remove-char (car l1) l2)))))

;; MAIN
(defun anagram-check ()
  (format t "Enter first string: ")
  (setq s1 (read-line))

  (format t "Enter second string: ")
  (setq s2 (read-line))

  ;; convert to list (allowed)
  (setq l1 (coerce s1 'list))
  (setq l2 (coerce s2 'list))

  (if (check-anagram l1 l2)
      (format t "Anagram~%")
      (format t "Not Anagram~%")))
