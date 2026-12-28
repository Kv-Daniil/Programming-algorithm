print("---Масив B уже відсортований: 1 прохід підтвердив відсутність обмінів, тому спрацював ранній вихід.---")
tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7],
}


def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    comps = swaps = passes = 0

    for i in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            comps += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
        if not swapped:
            break

    return a, comps, swaps, passes


for name, data in tests.items():
    res, comps, swaps, passes = bubble_sort(data)
    print(f"{name}: {res} | проходів={passes}, порівнянь={comps}, обмінів={swaps}")