from functools import lru_cache
import time


def fib_iter(n: int) -> int:
    """n-те число Фібоначчі (ітеративно)."""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fib_naive_rec(n: int) -> int:
    """n-те число Фібоначчі (наївна рекурсія)."""
    if n <= 1:
        return n
    return fib_naive_rec(n - 1) + fib_naive_rec(n - 2)


@lru_cache(maxsize=None)
def fib_rec(n: int) -> int:
    """n-те число Фібоначчі (рекурсія з мемоїзацією)."""
    if n <= 1:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)


n = int(input("n: "))
print("iter:", fib_iter(n))
print("memo_rec:", fib_rec(n))

t0 = time.perf_counter()
naive_res = fib_naive_rec(35)
t1 = time.perf_counter()

fib_rec.cache_clear()
t2 = time.perf_counter()
memo_res = fib_rec(35)
t3 = time.perf_counter()

print(f"n=35 naive_rec: {naive_res}, час: {t1 - t0:.6f} с")
print(f"n=35 memo_rec:  {memo_res}, час: {t3 - t2:.6f} с")