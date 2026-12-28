a = list(map(int, input("Ввести, без ком: ").split())) #[3, 9, 1, 9]
i1 = max(a)
i2 = min(a)
print(f"max={i1}, index {a.index(i1)}, min={i2}, index {a.index(i2)}")