from setuptools import setup, Extension


setup(
    name="fib_tools",
    version="9.5.1",
    ext_modules=[
        Extension("fibutils_long_c_api", ["fibutils_capi.c"]),
    ],
)
