tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7],
}


def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    comps = swaps = 0

    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comps += 1
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1

    return a, comps, swaps


for name, data in tests.items():
    res, comps, swaps = selection_sort(data)
    print(f"{name}: {res} | порівнянь={comps}, обмінів={swaps}")