from setuptools import setup
from Cython.Build import cythonize


setup(
    name="fib_cyth_tools",
    version="3.6.5",
    ext_modules=cythonize(["fibutils_cyth.pyx"]),
)
