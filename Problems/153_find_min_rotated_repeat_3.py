def findMin(arr):
    low = 0
    high = len(arr)-1

    while low < high:
        mid = (low + high) // 2
        if arr[mid] < arr[high]:
            high = mid
        else:
            low = mid + 1

    return arr[low]


print(findMin([3, 4, 5, 1, 2]))        # 1
print(findMin([4, 5, 6, 7, 0, 1, 2]))  # 0
print(findMin([11, 13, 15, 17]))       # 11
print(findMin([2, 1]))                 # 1
print(findMin([3, 1, 2]))              # 1