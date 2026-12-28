def power_iter(a: int, n: int) -> int:
    """a^n без ** (ітеративно)."""
    result = 1
    base = a
    exp = n
    while exp > 0:
        if exp % 2 == 1:
            result *= base
        base *= base
        exp //= 2
    return result


def power_rec(a: int, n: int) -> int:
    """a^n без ** за O(log n) (рекурсивно)."""
    if n == 0:
        return 1
    half = power_rec(a, n // 2)
    if n % 2 == 0:
        return half * half
    return half * half * a


a, n = map(int, input("a n: ").split())
print("iter:", power_iter(a, n))
print("rec: ", power_rec(a, n))