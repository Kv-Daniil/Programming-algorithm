a = [3, 1, 4, 1, 5, 9, 2, 6, 5]
b = [1, 5, 7, 9, 11]

set_a = set(a)
set_b = set(b)

common = set_a & set_b       # спільні елементи
only_a = set_a - set_b       # лише у першому
only_b = set_b - set_a       # лише у другому
union = set_a | set_b        # об'єднання

print("a & b =", common)
print("a - b =", only_a)
print("b - a =", only_b)
print("a | b =", union)