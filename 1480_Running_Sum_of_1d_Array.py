
"""
Problem: Running Sum of 1d Array
LeetCode: 1480
Difficulty: Easy

Topic:
- Arrays
- Prefix Sum

Approach:
- Initialize an empty list to store prefix sums.
- Maintain a running sum variable.
- Iterate through the array and add each element to the running sum.
- Append the updated running sum to the result.
- Return the prefix sum array.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix_sum = []
        summ = 0

        for num in nums:
            summ += num
            prefix_sum.append(summ)

        return prefix_sum
