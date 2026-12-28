from pathlib import Path


def sum_valid_numbers(path):
    total = 0
    invalid_positions = []

    try:
        with open(path, "r", encoding="utf-8") as f:
            tokens = f.read().split()
    except FileNotFoundError:
        return f"Файл не знайдено: {path}", invalid_positions
    except ValueError:
        return f"Помилка кодування файлу: {path}", invalid_positions

    for pos, token in enumerate(tokens, start=1):
        try:
            total += int(token)
        except ValueError:
            invalid_positions.append(pos)

    return total, invalid_positions


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    broken_path = base_dir / "demo" / "broken.txt"
    total, bad_positions = sum_valid_numbers(broken_path)
    print(f"Сума коректних чисел: {total}")
    print(f"Позиції помилкових токенів: {bad_positions}")