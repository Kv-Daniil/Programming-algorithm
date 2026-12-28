from pathlib import Path


def analyze_numbers(path):
    target = Path(path)
    try:
        with open(target, "r", encoding="utf-8") as f:
            tokens = f.read().split()
    except FileNotFoundError:
        return f"Файл не знайдено: {target}"
    except UnicodeDecodeError:
        return f"Помилка декодування (очікується UTF-8): {target}"
    except OSError as e:
        return f"Помилка читання файлу {target}: {e}"

    if not tokens:
        return {"sum": 0, "count": 0, "max": None, "min": None}

    try:
        numbers = [int(tok) for tok in tokens]
    except ValueError:
        return "Помилка формату: у файлі є некоректні числа"

    return {
        "sum": sum(numbers),
        "count": len(numbers),
        "max": max(numbers),
        "min": min(numbers),
    }


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    demo_dir = base_dir / "demo"
    print(analyze_numbers(demo_dir / "numbers.txt"))
    print(analyze_numbers(demo_dir / "broken.txt"))
    print(analyze_numbers(demo_dir / "missing.txt"))