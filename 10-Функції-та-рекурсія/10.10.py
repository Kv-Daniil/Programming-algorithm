def binary_iter(n: int) -> str:
    """Двійкове подання числа як рядок без bin() (ітеративно)."""
    if n == 0:
        return "0"
    bits = []
    while n > 0:
        bits.append(str(n % 2))
        n //= 2
    return "".join(reversed(bits))


def binary_rec(n: int) -> str:
    """Двійкове подання числа як рядок без bin() (рекурсивно)."""
    if n < 2:
        return str(n)
    return binary_rec(n // 2) + str(n % 2)


n = int(input("n: "))
print("iter:", binary_iter(n))
print("rec: ", binary_rec(n))