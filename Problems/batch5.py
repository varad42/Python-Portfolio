def reverse_in_place(nums):
    left = 0
    right = len(nums) - 1
    while left < right:
        temp = nums[left]
        nums[left] = nums[right]
        nums[right] = temp
        left += 1
        right -= 1
    return nums

nums = [1, 2, 3, 4, 5]
reverse_in_place(nums)
print(nums)    # [5, 4, 3, 2, 1]

nums2 = [1, 2, 3, 4]
reverse_in_place(nums2)
print(nums2)   # [4, 3, 2, 1]


def is_sorted(nums):
    left = 0
    right = 1
    while right < len(nums):
        if nums[left] > nums[right]:
            return False
        else:
            left += 1
            right += 1

    return True

print(is_sorted([1, 3, 7, 9]))   # True
print(is_sorted([1, 7, 3, 9]))   # False
print(is_sorted([2, 2, 5]))      # True   ← equal neighbours are fine
print(is_sorted([5]))            # True
print(is_sorted([]))             # True


def dedupe(nums):
    unique_store = []
    for i in range(len(nums)):
        if nums[i] in unique_store:
            continue
        else:
            unique_store.append(nums[i])
    return unique_store

print(dedupe([1, 3, 1, 5, 3]))   # [1, 3, 5]
print(dedupe([7, 7, 7]))         # [7]
print(dedupe([]))                # []

def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)

    return
print(two_sum([2, 7, 11, 15], 9))   # (0, 1)
print(two_sum([3, 2, 4], 6))        # (1, 2)   ← not (0, 0)
print(two_sum([3, 3], 6))           # (0, 1)
print(two_sum([1, 2, 3], 100))      # None

def freq(word):
    storage = {}
    for i in word:
        if i in storage:
            storage[i] = storage[i] + 1
        else:
            storage[i] = 1
    return storage

print(freq("banana"))   # {'b': 1, 'a': 3, 'n': 2}
print(freq("aaaa"))     # {'a': 4}
print(freq(""))         # {}