
"""
Problem: Subarray Sums Divisible by K
LeetCode: 974
Difficulty: Medium

Topic:
- Arrays
- Prefix Sum
- Hashing
- Remainder Technique

Approach:
1. Initialize the prefix sum and count to 0.
2. Initialize the hashmap with {0: 1} to account for subarrays
   whose prefix sum is directly divisible by k.
3. Calculate the running prefix sum and its remainder with k.
4. If the remainder already exists, add its frequency to count.
5. Update the remainder frequency in the hashmap.
6. Return the total count.

Time Complexity: O(n)
Space Complexity: O(min(n, k))
"""

class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        pre_sum = 0
        hm = {0: 1}
        count = 0
        for num in nums:
            pre_sum += num
            remainder = pre_sum % k
            if remainder in hm:
                count += hm[remainder]
                hm[remainder] += 1
            else:
                hm[remainder] = 1

        return count
