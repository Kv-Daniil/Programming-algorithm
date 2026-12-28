def binary_search_iter(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_rec(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    if left > right:
        return -1

    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_rec(arr, target, mid + 1, right)
    return binary_search_rec(arr, target, left, mid - 1)


arr = [1, 3, 5, 7, 9, 11]
targets = [0, 1, 2, 3, 5, 7, 8, 9, 11, 12]

all_match = True
for t in targets:
    it_res = binary_search_iter(arr, t)
    rec_res = binary_search_rec(arr, t)
    print(f"target={t}: iter={it_res}, rec={rec_res}")
    if it_res != rec_res:
        all_match = False

print("Усі результати збігаються:", all_match)