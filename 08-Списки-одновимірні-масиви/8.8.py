nums = [1, 2, 3, 4, 5]
k = 2

n = len(nums)
k %= n
shifted = nums[k:] + nums[:k]

print(shifted) 