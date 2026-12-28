a = [3, 1, 4, 1, 5, 9, 2, 6, 5]
b = [1, 5, 7, 9, 11]
sub = [1, 5]

set_a = set(a)
set_b = set(b)
set_sub = set(sub)

print("sub є підмножиною b:", set_sub.issubset(set_b))      # True
print("a є підмножиною b:", set_a.issubset(set_b))        # False
print("b є підмножиною a:", set_b.issubset(set_a))        # False
print("a і b не перетинаються:", set_a.isdisjoint(set_b))  # False
print("sub і [2, 8] не перетинаються:", set_sub.isdisjoint({2, 8}))  # True