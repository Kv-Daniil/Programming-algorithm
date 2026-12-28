from datetime import datetime
from pathlib import Path


def append_log(path, message):
    target = Path(path)
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        return f"Не вдалося створити директорію для {target}: {e}"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {message}\n"

    try:
        with open(target, "a", encoding="utf-8") as f:
            f.write(entry)
    except (OSError, UnicodeEncodeError) as e:
        return f"Помилка запису у журнал {target}: {e}"

    try:
        with open(target, "r", encoding="utf-8") as f:
            return f.read()
    except (FileNotFoundError, UnicodeDecodeError, OSError) as e:
        return f"Помилка читання журналу {target}: {e}"


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    log_path = base_dir / "demo" / "app.log"
    append_log(log_path, "Перший запис")
    content = append_log(log_path, "Другий запис")
    print(content)