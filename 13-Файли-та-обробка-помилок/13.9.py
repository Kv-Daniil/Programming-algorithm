class InvalidGradeError(ValueError):
    """Виникає, коли бал виходить за межі діапазону 0..100."""


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError:
        return None


def validate_grade(score):
    if isinstance(score, bool) or not isinstance(score, (int, float)):
        raise InvalidGradeError(f"Некоректний тип балу: {score}")
    if not (0 <= score <= 100):
        raise InvalidGradeError(f"Бал має бути в межах 0..100, отримано: {score}")
    return score


if __name__ == "__main__":
    print(safe_divide(10, 2))      # 5.0
    print(safe_divide(10, 0))      # None
    print(safe_divide("10", 2))    # None

    for value in (0, 85, 100, -1, 101):
        try:
            print("OK:", validate_grade(value))
        except InvalidGradeError as e:
            print("Помилка:", e)