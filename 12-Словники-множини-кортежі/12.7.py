from collections import defaultdict

students = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]


def ects(score):
    if score >= 90:
        return "A"
    if score >= 82:
        return "B"
    if score >= 74:
        return "C"
    if score >= 64:
        return "D"
    if score >= 60:
        return "E"
    return "FX"


grouped = defaultdict(list)
for name, score in students:
    grouped[ects(score)].append(name)

print(dict(grouped))