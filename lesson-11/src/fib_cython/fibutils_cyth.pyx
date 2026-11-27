
cpdef int fib_cython_rec(int n):
    if n <= 2:
        return 1

    return fib_cython_rec(n - 2) + fib_cython_rec(n - 1)


cpdef int fib_cython_iter(int n):
    cdef int a = 0
    cdef int b = 1
    cdef int i = 0

    for i in range(n):
        a, b = b, a + b

    return a


def fib_cython_iter_long(int n):
    a, b = 0, 1
    cdef int i = 0

    for i in range(n):
        a, b = b, a + b

    return a
