import ctypes
import time

import cffi
from fib_native import fib_native_rec, fib_native_iter
from fibutils_long_c_api import fib_rec_c_api, fib_iter_c_api, fib_iter_long_c_api
from fibutils_cyth import fib_cython_rec, fib_cython_iter, fib_cython_iter_long


def run_fib_native(n_rec, n_iter, n_long):
    t1 = time.time()
    res_rec = fib_native_rec(n_rec)
    t2 = time.time()

    t3 = time.time()
    res_iter = fib_native_iter(n_iter)
    t4 = time.time()

    t5 = time.time()
    res_long = fib_native_iter(n_long)
    t6 = time.time()

    print(f"[python-rec]  {res_rec=}, time={t2 - t1}")
    print(f"[python-iter] {res_iter=}, time={t4 - t3}")
    print(f"[python-long] time={t6 - t5}")

    return res_long


def run_fib_ctypes(n_rec, n_iter):
    lib = ctypes.CDLL("./fib_ctypes/libfibutils.so")

    lib.fib_c_rec.argtypes = (ctypes.c_int,)
    lib.fib_c_rec.restype = ctypes.c_int

    lib.fib_c_iter.argtypes = (ctypes.c_int,)
    lib.fib_c_iter.restype = ctypes.c_int

    t1 = time.time()
    res_rec = lib.fib_c_rec(n_rec)
    t2 = time.time()

    t3 = time.time()
    res_iter = lib.fib_c_iter(n_iter)
    t4 = time.time()

    print(f"[ctypes-rec]  {res_rec=}, time={t2 - t1}")
    print(f"[ctypes-iter] {res_iter=}, time={t4 - t3}")


def run_fib_cffi(n_rec, n_iter):
    ffi = cffi.FFI()
    lib = ffi.dlopen("./fib_ctypes/libfibutils.so")

    ffi.cdef("int fib_c_rec(int n);")
    ffi.cdef("int fib_c_iter(int n);")

    t1 = time.time()
    res_rec = lib.fib_c_rec(n_rec)
    t2 = time.time()

    t3 = time.time()
    res_iter = lib.fib_c_iter(n_iter)
    t4 = time.time()

    print(f"[cffi-rec]  {res_rec=}, time={t2 - t1}")
    print(f"[cffi-iter] {res_iter=}, time={t4 - t3}")


def run_fib_c_api(n_rec, n_iter, n_long):
    t1 = time.time()
    res_rec = fib_rec_c_api(n_rec)
    t2 = time.time()

    t3 = time.time()
    res_iter = fib_iter_c_api(n_iter)
    t4 = time.time()

    t5 = time.time()
    res_long = fib_iter_long_c_api(n_long)
    t6 = time.time()

    print(f"[c-api-rec]  {res_rec=}, time={t2 - t1}")
    print(f"[c-api-iter] {res_iter=}, time={t4 - t3}")
    print(f"[c-api-long] time={t6 - t5}")

    return res_long


def run_fib_cython(n_rec, n_iter, n_long):
    t1 = time.time()
    res_rec = fib_cython_rec(n_rec)
    t2 = time.time()

    t3 = time.time()
    res_iter = fib_cython_iter(n_iter)
    t4 = time.time()

    t5 = time.time()
    res_long = fib_cython_iter_long(n_long)
    t6 = time.time()

    print(f"[cython-rec]  {res_rec=}, time={t2 - t1}")
    print(f"[cython-iter] {res_iter=}, time={t4 - t3}")
    print(f"[cython-long] time={t6 - t5}")

    return res_long


def run():
    print("------\n")
    n_rec = 40
    n_iter = 41
    n_long = 1_000_000

    long_native = run_fib_native(n_rec, n_iter, n_long)
    print("------\n")

    run_fib_ctypes(n_rec, n_iter)
    print("------\n")

    run_fib_cffi(n_rec, n_iter)
    print("------\n")

    long_capi = run_fib_c_api(n_rec, n_iter, n_long)
    print(f"{long_native == long_capi=}")
    print("------\n")

    long_cyth = run_fib_cython(n_rec, n_iter, n_long)
    print(f"{long_native == long_cyth=}")
    print("------\n")


if __name__ == "__main__":
    run()
