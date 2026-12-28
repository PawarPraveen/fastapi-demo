import random
def continue_subarr(arr, n):
    res = []
    for i in range(n):
        curr = arr[i]
        res.append([curr])  # Include the single element subarray
        for j in range(i + 1, n):
            res.append(arr[i:j + 1])
        #print(f"Subarrays starting with {curr}: {res}")
        
    return res


n = int(input("Enter the number of elements in the array: "))
nums = [random.randint(1, 100) for _ in range(n)]
print("Random array:", nums)    
subarrays = continue_subarr(nums, n)
print("All subarrays in the array:", subarrays)
