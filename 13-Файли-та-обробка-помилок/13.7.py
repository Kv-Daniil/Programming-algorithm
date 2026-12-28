import csv
from pathlib import Path


def load_students_csv(path):
    grades = {}
    try:
        with open(path, "r", encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            for row_num, row in enumerate(reader, start=1):
                if not row:
                    continue
                if len(row) < 2:
                    return f"Помилка формату в рядку {row_num}: очікується 'прізвище,бал'"
                name = row[0].strip()
                raw_score = row[1].strip()
                try:
                    grades[name] = float(raw_score)
                except ValueError:
                    return f"Помилка формату в рядку {row_num}: '{raw_score}' не є числом"
    except FileNotFoundError:
        return f"Файл не знайдено: {path}"
    except ValueError:
        return f"Помилка кодування файлу: {path}"

    if not grades:
        return grades, 0.0

    average = sum(grades.values()) / len(grades)
    return grades, average


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    csv_path = base_dir / "demo" / "students.csv"
    print(load_students_csv(csv_path))
    print(load_students_csv(base_dir / "demo" / "missing.csv"))