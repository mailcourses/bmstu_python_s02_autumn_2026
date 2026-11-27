import random

import cffi


def run_sum():
    ffi = cffi.FFI()
    lib = ffi.dlopen("../fib_ctypes/libfibutils.so")

    ffi.cdef("int sum(int *arr, int len);")

    nums = [random.randint(-10, 200) for _ in range(200)]

    c_arr = ffi.new("int[]", nums)
    result = lib.sum(c_arr, len(nums))

    print(f"{result=}, {result == sum(nums)}")


def build_mult():
    ffi = cffi.FFI()

    ffi.cdef("int mult(int a, int b, int c);")

    ffi.set_source(
        "libmult",
        """
        int mult(int a, int b, int c)
        {
            return a * b * c;
        }
        """
    )
    ffi.compile()


def run_mult():
    import libmult

    print(f"{libmult.lib.mult(2, 4, 5)=}")
    print(f"{libmult.lib.mult(-2, -4, -9)=}")



if __name__ == "__main__":
    run_sum()
    build_mult()
    run_mult()
