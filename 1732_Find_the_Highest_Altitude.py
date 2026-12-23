
"""
Problem: Find the Highest Altitude
LeetCode: 1732
Difficulty: Easy

Topic:
- Arrays
- Prefix Sum

Approach:
1. Initialize the running sum and maximum altitude to 0.
2. Traverse the gain array and update the running sum.
3. Update the maximum altitude whenever the running sum is greater.
4. Return the maximum altitude.

Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        pre_sum = 0
        summ = 0
        for num in gain:
            summ += num
            if summ > pre_sum:
                pre_sum = summ
        
        return pre_sum
