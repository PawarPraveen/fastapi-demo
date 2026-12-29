import random

def max_profit(prices):
    max_profit = 0
    min_price = float("inf")
    for num in prices:
        min_price = min(min_price, num)
        max_profit = max(max_profit, num - min_price)
    return max_profit
        
        
n = int(input("Enter the number of elements in the array: "))
nums = [random.randint(1, 10) for _ in range(n)]
print("Generated array:", nums)
profit = max_profit(nums)
print("Maximum profit:", profit)