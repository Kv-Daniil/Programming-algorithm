import json
from pathlib import Path


def save_and_verify_students_json(students, path):
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(target, "w", encoding="utf-8") as f:
            json.dump(students, f, ensure_ascii=False, indent=2)

        with open(target, "r", encoding="utf-8") as f:
            loaded = json.load(f)
    except FileNotFoundError:
        return f"Файл не знайдено: {target}"
    except ValueError as e:
        return f"Помилка JSON/кодування: {e}"

    return loaded == students, loaded


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    json_path = base_dir / "demo" / "students.json"
    sample = {"Шевченко": 92, "Коваль": 74, "Бондар": 92, "Ткач": 58}
    print(save_and_verify_students_json(sample, json_path))