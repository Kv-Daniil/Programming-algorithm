A = [5, 2, 9, 1, 5, 6]


def linear_search(arr, target):
    comps = 0
    for i in range(len(arr)):
        comps += 1
        if arr[i] == target:
            return i, comps
    return -1, comps


idx, comps = linear_search(A, 9)
print(f"A, 9 -> індекс {idx} ({comps} порівняння)")

idx, comps = linear_search(A, 100)
print(f"A, 100 -> {idx} ({comps} порівнянь)")