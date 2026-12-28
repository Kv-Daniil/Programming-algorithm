grades = {"Шевченко": 92, "Коваль": 74, "Бондар": 92, "Ткач": 58}

result = sorted(grades.items(), key=lambda x: (-x[1], x[0]))
print(result)