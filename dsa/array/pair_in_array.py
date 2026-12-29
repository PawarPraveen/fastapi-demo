import random

def Arrpair(arr, n):
    res = []
    for i in range(n):
        curr = arr[i]
        for j in range(i + 1, n):
            res.append((curr, arr[j]))
    return res

n = int(input("Enter the number of elements in the array: "))
nums = [random.randint(1, 100) for _ in range(n)]
print("Random array:", nums)
pairs = Arrpair(nums, n)
print("All pairs in the array:", pairs)