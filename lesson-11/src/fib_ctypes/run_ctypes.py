import ctypes
import random


def run_sum():
    lib = ctypes.CDLL("./libfibutils.so")
    lib.sum.argtypes = (ctypes.POINTER(ctypes.c_int), ctypes.c_int)
    lib.sum.restype = ctypes.c_int

    nums = [random.randint(-10, 200) for _ in range(200)]

    arr_len = len(nums)
    arr_type = ctypes.c_int * arr_len
    result = lib.sum(arr_type(*nums), ctypes.c_int(arr_len))

    print(f"{result=}, {result == sum(nums)}")


def run_strstr():
    lib = ctypes.CDLL(None)
    lib.strstr.argtypes = (ctypes.c_char_p, ctypes.c_char_p)
    lib.strstr.restype = ctypes.c_char_p

    print(f"{lib.strstr(b'qwerty', b'qw')=}")
    print(f"{lib.strstr(b'qwerty', b'y')=}")
    print(f"{lib.strstr(b'qwerty', b'er')=}")
    print(f"{lib.strstr(b'qwerty', b'data')=}")


if __name__ == "__main__":
    run_sum()
    run_strstr()
