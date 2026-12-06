import time


def fib(n):
    if n <= 1:
        return n

    return fib(n - 1) + fib(n - 2)


def iter_fib(n):
    a = 0
    b = 1

    for i in range(n):
        a, b = b, a + b

    return a


def log_fib(n):
    if n <= 1:
        return n

    k = n // 2

    a = log_fib_pair(k)

    if n % 2 == 0:
        return a[0] * (2 * a[1] - a[0])
    else:
        return a[0] ** 2 + a[1] ** 2


def log_fib_pair(n):
    if n == 0:
        return (0, 1)

    a, b = log_fib_pair(n // 2)

    c = a * (2 * b - a)
    d = a * a + b * b

    if n % 2 == 0:
        return (c, d)
    else:
        return (d, c + d)


if __name__ == "__main__":
    n = 40

    print("FIB iterative version.....")
    start = time.perf_counter()
    print(iter_fib(n))
    print("Time:", time.perf_counter() - start)
    print()

    print("FIB recursive version O(log n).....")
    start = time.perf_counter()
    print(log_fib(n))
    print("Time:", time.perf_counter() - start)
    print()

    print("FIB recursive version.....")
    start = time.perf_counter()
    print(fib(n))
    print("Time:", time.perf_counter() - start)
