tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7],
}


def insertion_sort(arr):
    a = arr.copy()
    n = len(a)
    comps = shifts = 0

    for i in range(1, n):
        key = a[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if a[j] > key:
                a[j + 1] = a[j]
                shifts += 1
                j -= 1
            else:
                break
        a[j + 1] = key

    return a, comps, shifts


for name in ["A", "B", "C"]:
    res, comps, shifts = insertion_sort(tests[name])
    print(f"{name}: {res} | порівнянь={comps}, зсувів={shifts}")