tests = {
    "A": [5, 2, 9, 1, 5, 6],
    "B": [1, 2, 3, 4, 5],
    "C": [5, 4, 3, 2, 1],
    "D": [],
    "E": [7],
}


def merge_sort(arr, depth=0):
    if len(arr) <= 1:
        return arr, depth

    mid = len(arr) // 2
    left, left_depth = merge_sort(arr[:mid], depth + 1)
    right, right_depth = merge_sort(arr[mid:], depth + 1)

    # Злиття двох відсортованих списків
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

    return merged, max(left_depth, right_depth)


for name, data in tests.items():
    res, depth = merge_sort(data)
    print(f"{name}: {res} | глибина рекурсії={depth}")