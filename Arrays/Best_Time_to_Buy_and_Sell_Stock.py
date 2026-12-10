'''
problem: Best Time to Buy and Sell Stock
Platform: LeetCode
Problem NO: 121
Description: You are given an array prices where prices[i] is the price of a given stock on the ith day.
Approach: Keep track of the minimum price seen so far and the maximum profit that can be obtained.
Time Complexity: O(n) where n is the number of elements in the input array, since we need to traverse the entire array once.
space Complexity: O(1) since we are using only a constant amount of extra space.
'''

def maxProfit(prices: list[int]):
    max_profit = 0
    min_price= prices[0]

    for i in range(len(prices)):
        profit = prices[i]-min_price
        max_profit = max(max_profit,profit)
        min_price = min(min_price,prices[i])
    return max_profit