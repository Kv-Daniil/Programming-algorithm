students = [("Шевченко", 92), ("Коваль", 74), ("Бондар", 92), ("Ткач", 58)]

grades = dict(students)  # прізвище -> бал

best_name, best_score = max(students, key=lambda item: item[1])
worst_name, worst_score = min(students, key=lambda item: item[1])

print("Словник:", grades)
print(f"найкращий: {best_name} ({best_score}), найгірший: {worst_name} ({worst_score})")