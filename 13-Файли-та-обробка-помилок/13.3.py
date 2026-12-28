from pathlib import Path


def write_powers_table(path, n):
    if n < 1:
        raise ValueError("n має бути >= 1")

    target = Path(path)
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        return f"Не вдалося створити директорію для {target}: {e}"

    lines = [f"{'n':>4} {'n^2':>6} {'n^3':>8}"]
    for i in range(1, n + 1):
        lines.append(f"{i:>4} {i ** 2:>6} {i ** 3:>8}")

    try:
        with open(target, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    except (OSError, UnicodeEncodeError) as e:
        return f"Помилка запису у файл {target}: {e}"

    return str(target)


def read_powers_table(path):
    target = Path(path)
    try:
        with open(target, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Файл не знайдено: {target}"
    except UnicodeDecodeError:
        return f"Помилка декодування (очікується UTF-8): {target}"
    except OSError as e:
        return f"Помилка читання файлу {target}: {e}"


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    table_path = base_dir / "demo" / "powers.txt"
    try:
        result = write_powers_table(table_path, 5)
        if result == str(table_path):
            print(read_powers_table(table_path))
        else:
            print(result)
    except ValueError as e:
        print(e)