import random
def max_subarr_sum(arr):
    max_sum =float("-inf")
    curr_sum = 0
    for num in arr:
        curr_sum = max(curr_sum + num, num)
        max_sum = max(max_sum, curr_sum)
    return max_sum



n = int(input("Enter the number of elements in the array: "))
nums = [random.randint(-10, 10) for _ in range(n)]
print("Generated array:", nums)
print("Maximum subarray sum:", max_subarr_sum(nums))