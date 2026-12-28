tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7],
}


def quick_sort(arr):
    comps = 0

    def _sort(a):
        nonlocal comps
        if len(a) <= 1:
            return a

        pivot = a[-1]  # обраний pivot — останній елемент
        left = []
        right = []
        for x in a[:-1]:
            comps += 1
            if x <= pivot:
                left.append(x)
            else:
                right.append(x)

        return _sort(left) + [pivot] + _sort(right)

    res = _sort(arr)
    return res, comps


for name, data in tests.items():
    res, comps = quick_sort(data)
    print(f"{name}: {res} | порівнянь={comps}")

print("\nГірший випадок для pivot = a[-1]: набори B та C (максимум порівнянь)")