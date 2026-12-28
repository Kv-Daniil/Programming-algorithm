from pathlib import Path


def sort_numbers_exclusive(input_path, output_path):
    source = Path(input_path)
    target = Path(output_path)

    try:
        with open(source, "r", encoding="utf-8") as f:
            tokens = f.read().split()
    except FileNotFoundError:
        return f"Вхідний файл не знайдено: {source}"
    except UnicodeDecodeError:
        return f"Помилка декодування вхідного файлу (очікується UTF-8): {source}"
    except OSError as e:
        return f"Помилка читання вхідного файлу {source}: {e}"

    try:
        numbers = sorted(int(tok) for tok in tokens)
    except ValueError:
        return "Помилка формату: у вхідному файлі є некоректні числа"

    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        return f"Не вдалося створити директорію для {target}: {e}"

    try:
        with open(target, "x", encoding="utf-8") as f:
            f.write(" ".join(str(n) for n in numbers) + "\n")
    except FileExistsError:
        return f"Попередження: файл {target} уже існує, перезапис скасовано"
    except (OSError, UnicodeEncodeError) as e:
        return f"Помилка запису у файл {target}: {e}"

    return f"Записано у {target}"


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    src = base_dir / "demo" / "numbers.txt"
    dst = base_dir / "demo" / "numbers_sorted.txt"
    print(sort_numbers_exclusive(src, dst))
    print(sort_numbers_exclusive(src, dst))