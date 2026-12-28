def list_sum_iter(a: list[int]) -> int:
    """Сума елементів списку без sum() (ітеративно)."""
    total = 0
    for x in a:
        total += x
    return total


def list_sum_rec(a: list[int]) -> int:
    """Сума елементів списку без sum() (рекурсивно)."""
    if not a:
        return 0
    return a[0] + list_sum_rec(a[1:])


raw = input("елементи через пробіл: ").split()
a = [int(x) for x in raw]
print("iter:", list_sum_iter(a))
print("rec: ", list_sum_rec(a))