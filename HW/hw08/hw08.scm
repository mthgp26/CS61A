(define (ascending? s) 
    (cond 
        ((or (null? s) (null? (cdr s))) #t)
        ((<= (car s) (car (cdr s))) (ascending? (cdr s)))
        (else #f)
    )
)

(define (my-filter pred s) 
    (cond 
        ((null? s) s)
        ((null? (cdr s)) 
            (if (pred (car s))
                s
                nil
            )
        )
        (else 
            (if (pred (car s))
                (cons (car s) (my-filter pred (cdr s))) 
                (my-filter pred (cdr s))
            )
            
        )
    )
)

(define (interleave lst1 lst2) 
    (cond 
        ((null? lst1) lst2)
        ((null? lst2) lst1)
        (else 
            (cons 
                (car lst1)
                (cons 
                    (car lst2)
                    (interleave (cdr lst1) (cdr lst2))
                )
            )
        )
    )
)

(define (no-repeats s) 
    (cond 
        ((null? s) s); s is empty, return s
        ((null? (cdr s)) s); s has only one element, return s
        (else 
            (cons ; [s[0]] + no_repeats(my_filter(pred, s[1:]))
                (car s)
                (no-repeats 
                    (my-filter 
                        (lambda (x) 
                            (if (= x (car s))
                                #f
                                #t
                            )
                        ); pred
                        (cdr s); s[1:]
                    )
                )
            )
        )
    )  
)
