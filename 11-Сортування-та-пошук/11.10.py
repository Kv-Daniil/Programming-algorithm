import random
import time


# Вибором (з 11.1)
def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
    return a


# Вставками (з 11.2)
def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# Бульбашкою з ранньою зупинкою (з 11.3)
def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


# Злиттям (з 11.4)
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


# Швидке сортування (з 11.5)
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)


random.seed(42)
data = [random.randint(0, 10000) for _ in range(2000)]

algorithms = [
    ("вибором", selection_sort),
    ("вставками", insertion_sort),
    ("бульбашкою", bubble_sort),
    ("злиттям", merge_sort),
    ("quicksort", quick_sort),
    ("sorted()", sorted),
]

results = []
for name, fn in algorithms:
    start = time.perf_counter()
    res = fn(data)
    elapsed = time.perf_counter() - start
    results.append((name, elapsed))

print(f"{'Алгоритм':<14} {'Час (с)':>10}")
print("-" * 26)
for name, elapsed in results:
    print(f"{name:<14} {elapsed:>10.4f}")