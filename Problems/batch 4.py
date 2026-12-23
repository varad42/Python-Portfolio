def stats(nums):
    sum = 0
    count = 0
    for i in nums:
        sum += i
        count += 1

    return sum, sum/count


print(stats([4, 8, 15, 16]))     # (43, 10.75)
print(stats([5]))                # (5, 5.0)
print(stats([2, 4, 6, 8, 10]))   # (30, 6.0)


def find_max(nums):
    max = nums[0]
    for i in nums:
        if i > max:
            max = i
    return max
print(find_max([10, 5, 8, 20, 3]))   # 20
print(find_max([7]))                 # 7
print(find_max([-5, -2, -9]))        # -2   ← the trap


def count_even_odd(nums):
    even = 0
    odd = 0
    for i in nums:
        if i%2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd

print(count_even_odd([1, 2, 3, 4, 5, 6]))   # (3, 3)
print(count_even_odd([2, 4, 8]))            # (3, 0)
print(count_even_odd([]))                   # (0, 0)


def find(nums, target):
    for i in range(len(nums)):
        if target == nums[i]:
            return i

    return -1
print(find([4, 8, 15, 16], 15))   # 2
print(find([4, 8, 15, 16], 4))    # 0
print(find([4, 8, 15, 16], 99))   # -1
print(find([7, 7, 7], 7))         # 0   ← first occurrence

def second_largest(nums):
    if len(nums) < 2:
        raise ValueError("need at least 2 elements")

    # start from the first two REAL elements: bigger leads
    if nums[0] > nums[1]:
        largest, second = nums[0], nums[1]
    else:
        largest, second = nums[1], nums[0]

    for i in range(2, len(nums)):
        if nums[i] > largest:
            second = largest       # demote the old champion FIRST
            largest = nums[i]      # then crown the new one
        elif nums[i] > second:     # no "!= largest": duplicates count
            second = nums[i]

    return second

print(second_largest([10, 5, 8, 20, 3]))   # 10
print(second_largest([20, 10]))            # 10
print(second_largest([5, 20, 20, 3]))      # 20   (duplicates count)
print(second_largest([-5, -2, -9]))        # -5