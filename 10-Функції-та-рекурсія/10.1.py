def factorial_iter(n: int) -> int:
    """Обчислює n! ітеративно."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_rec(n: int) -> int:
    """Обчислює n! рекурсивно."""
    if n <= 1:
        return 1
    return n * factorial_rec(n - 1)


n = int(input("n: "))
print("iter:", factorial_iter(n))
print("rec: ", factorial_rec(n))