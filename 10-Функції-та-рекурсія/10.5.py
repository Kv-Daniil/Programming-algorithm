from functools import lru_cache
import time


def gcd_iter(a: int, b: int) -> int:
    """Найбільший спільний дільник (алгоритм Евкліда, ітеративно)."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def gcd_rec(a: int, b: int) -> int:
    """Найбільший спільний дільник (алгоритм Евкліда, рекурсивно)."""
    a, b = abs(a), abs(b)
    if b == 0:
        return a
    return gcd_rec(b, a % b)


a, b = map(int, input("a b: ").split())
print("iter:", gcd_iter(a, b))
print("rec: ", gcd_rec(a, b))