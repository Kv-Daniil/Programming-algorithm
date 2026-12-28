def binary_search_iter(arr, target):
    left = 0
    right = len(arr) - 1
    mids = []

    while left <= right:
        mid = (left + right) // 2
        mids.append(mid)

        if arr[mid] == target:
            return mid, mids
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1, mids


arr = [1, 3, 5, 7, 9, 11]
idx, mids = binary_search_iter(arr, 9)
print(f"{arr}, 9 -> mid: {', '.join(map(str, mids))} -> індекс {idx}")