def digit_count_iter(n: int) -> int:
    """Кількість цифр числа (ітеративно)."""
    if n == 0:
        return 1
    count = 0
    while n > 0:
        count += 1
        n //= 10
    return count


def digit_count_rec(n: int) -> int:
    """Кількість цифр числа (рекурсивно)."""
    if n < 10:
        return 1
    return 1 + digit_count_rec(n // 10)


n = int(input("n: "))
print("iter:", digit_count_iter(n))
print("rec: ", digit_count_rec(n))