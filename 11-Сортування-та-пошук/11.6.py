def insertion_sort_key(arr, key=lambda x: x, reverse=False):
    a = arr.copy()
    for i in range(1, len(a)):
        item = a[i]
        k = key(item)
        j = i - 1
        while j >= 0:
            cond = key(a[j]) < k if reverse else key(a[j]) > k
            if cond:
                a[j + 1] = a[j]
                j -= 1
            else:
                break
        a[j + 1] = item
    return a


nums = [5, 2, 9, 1, 5, 6]
print("За спаданням:", insertion_sort_key(nums, reverse=True))

mod_nums = [-5, 2, -1, 3]
print("За модулем:", insertion_sort_key(mod_nums, key=abs))