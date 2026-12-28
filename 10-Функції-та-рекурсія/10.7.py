def reverse_number_iter(n: int) -> int:
    """Число, записане цифрами у зворотному порядку (ітеративно)."""
    sign = -1 if n < 0 else 1
    n = abs(n)
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return sign * rev


def reverse_number_rec(n: int, acc: int = 0) -> int:
    """Число, записане цифрами у зворотному порядку (рекурсивно)."""
    if n < 0:
        return -reverse_number_rec(-n, acc)
    if n == 0:
        return acc
    return reverse_number_rec(n // 10, acc * 10 + n % 10)


n = int(input("n: "))
print("iter:", reverse_number_iter(n))
print("rec: ", reverse_number_rec(n))