
"""
Problem: Binary Subarrays With Sum
LeetCode: 930
Difficulty: Medium

Topic:
- Arrays
- Prefix Sum
- Hashing

Approach:
1. Initialize the prefix sum and count to 0.
2. Initialize the hashmap with {0: 1}.
3. Traverse the array and update the running prefix sum.
4. Check whether (prefix_sum - goal) exists in the hashmap.
5. If it exists, add its frequency to the count.
6. Update the frequency of the current prefix sum.
7. Return the total count.

Time Complexity: O(n)
Space Complexity: O(n)
"""

class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        pre_sum = 0
        hm = {0: 1}
        count = 0

        for num in nums:
            pre_sum += num
            if (pre_sum - goal) in hm:
                count += hm[pre_sum - goal]

            hm[pre_sum] = hm.get(pre_sum, 0) + 1

        return count
