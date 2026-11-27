#include <Python.h>


int fib_rec_impl(int n)
{
    if (n <= 2)
        return 1;

    return fib_rec_impl(n - 2) + fib_rec_impl(n - 1);
}


int fib_iter_impl(int n)
{
    int a = 0, b = 1;

    for (int i = 0; i < n; ++i)
    {
        int tmp = b;
        b = a + b;
        a = tmp;
    }
    return a;
}


static PyObject *fib_rec_c_api(PyObject *self, PyObject *args)
{
    int n;
    if (!PyArg_ParseTuple(args, "i", &n))
        return NULL;

    if (n < 1)
    {
        PyErr_SetString(PyExc_ValueError, "n must be int > 0");
        return NULL;
    }

    int res = fib_rec_impl(n);

    return PyLong_FromLong(res);
}


static PyObject *fib_iter_c_api(PyObject *self, PyObject *args)
{
    int n;
    if (!PyArg_ParseTuple(args, "i", &n))
        return NULL;

    if (n < 1)
    {
        PyErr_SetString(PyExc_ValueError, "n must be int > 0");
        return NULL;
    }

    int res = fib_iter_impl(n);

    return PyLong_FromLong(res);
}


static PyObject *fib_iter_long_c_api(PyObject *self, PyObject *args)
{
    int n;
    if (!PyArg_ParseTuple(args, "i", &n))
        return NULL;

    if (n < 1)
    {
        PyErr_SetString(PyExc_ValueError, "n must be int > 0");
        return NULL;
    }

    PyObject *a = PyLong_FromLong(0);
    if (!a)
        return NULL;

    PyObject *b = PyLong_FromLong(1);
    if (!b)
    {
        Py_DECREF(a);
        return NULL;
    }

    for (int i = 0; i < n; ++i)
    {
        PyObject *tmp = PyNumber_Add(a, b);
        if (!tmp)
        {
            Py_DECREF(a);
            Py_DECREF(b);
            return NULL;
        }
        Py_DECREF(a);
        a = b;
        b = tmp;
    }

    Py_DECREF(b);
    return a;
}


static PyMethodDef methods[] = {
    {"fib_rec_c_api", fib_rec_c_api, METH_VARARGS, "N-th fib number rec, c-api"},
    {"fib_iter_c_api", fib_iter_c_api, METH_VARARGS, "N-th fib number iter, c-api"},
    {"fib_iter_long_c_api", fib_iter_long_c_api, METH_VARARGS, "N-th fib number iter long, c-api"},
    {NULL, NULL, 0, NULL}
};


static struct PyModuleDef fibutils_module = {
    PyModuleDef_HEAD_INIT, "fibutils_long_c_api", "fib module", -1, methods
};


PyMODINIT_FUNC PyInit_fibutils_long_c_api()
{
    return PyModule_Create( &fibutils_module );
}
