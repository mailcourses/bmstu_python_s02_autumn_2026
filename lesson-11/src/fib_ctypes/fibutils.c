int fib_c_rec(int n)
{
    if (n <= 2)
        return 1;

    return fib_c_rec(n - 2) + fib_c_rec(n - 1);
}


int fib_c_iter(int n)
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


int sum(int *arr, int len)
{
    int res = 0;

    for (int i = 0; i < len; ++i)
    {
        res += arr[i];
    }
    return res;
}
