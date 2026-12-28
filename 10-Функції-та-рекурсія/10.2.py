def digit_sum_iter(n: int) -> int:
    """Обчислює суму цифр числа ітеративно."""
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def digit_sum_rec(n: int) -> int:
    """Обчислює суму цифр числа рекурсивно."""
    if n == 0:
        return 0
    return n % 10 + digit_sum_rec(n // 10)


n = int(input("n: "))
print("iter:", digit_sum_iter(n))
print("rec: ", digit_sum_rec(n))