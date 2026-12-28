from pathlib import Path

def wc_stats(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        return f"Файл не знайдено: {path}"
    except ValueError:
        return f"Помилка декодування файлу: {path}"

    lines = content.splitlines()
    words = content.split()
    chars = len(content)

    return {
        "lines": len(lines),
        "words": len(words),
        "chars": chars,
    }


if __name__ == "__main__":
    print(wc_stats("demo/text.txt"))
    print(wc_stats("demo/missing.txt"))

BASE_DIR = Path(__file__).resolve().parent
print(wc_stats(BASE_DIR / "demo" / "text.txt"))