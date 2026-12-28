def is_palindrome_iter(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом (ітеративно)."""
    cleaned = [ch.lower() for ch in s if ch.isalpha()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def is_palindrome_rec(s: str) -> bool:
    """Перевіряє, чи є рядок паліндромом (рекурсивно)."""
    cleaned = [ch.lower() for ch in s if ch.isalpha()]

    def check(left: int, right: int) -> bool:
        if left >= right:
            return True
        if cleaned[left] != cleaned[right]:
            return False
        return check(left + 1, right - 1)

    return check(0, len(cleaned) - 1)


s = input("s: ")
print("iter:", is_palindrome_iter(s))
print("rec: ", is_palindrome_rec(s))