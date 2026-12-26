
"""
Problem: Count Number of Nice Subarrays
LeetCode: 1248
Difficulty: Medium

Topic:
- Arrays
- Prefix Sum
- Hashing

Approach:
1. Initialize the prefix sum and count to 0.
2. Initialize the hashmap with {0: 1}.
3. Convert each number into 0 if even or 1 if odd using num % 2.
4. Update the running prefix sum.
5. Check whether (prefix_sum - k) exists in the hashmap.
6. Add its frequency to the count if it exists.
7. Update the frequency of the current prefix sum.
8. Return the total count.

Time Complexity: O(n)
Space Complexity: O(min(n, k))
"""

class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        pre_sum = 0
        hm = {0: 1}
        count = 0

        for num in nums:
            odd = num % 2
            pre_sum += odd
            if (pre_sum - k) in hm:
                count += hm[pre_sum - k]
            hm[pre_sum] = hm.get(pre_sum, 0) + 1

        return count
