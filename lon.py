# -*- coding: utf-8 -*-
"""
Created on Wed Apr  8 21:23:49 2026

@author: anampCompanies (asked)
Amazon
Microsoft
Flipkart
Paytm
Adobe22
Given an array nums of size n and an integer k, find the length of the longest sub-array that sums to k. If no such sub-array exists, return 0.


Example 1

Input: nums = [10, 5, 2, 7, 1, 9],  k=15

Output: 4

Explanation:

The longest sub-array with a sum equal to 15 is [5, 2, 7, 1], which has a length of 4. This sub-array starts at index 1 and ends at index 4, and the sum of its elements (5 + 2 + 7 + 1) equals 15. Therefore, the length of this sub-array is 4.


"""

class Solution:
    def longestSubarray(self, nums, k):
        prefix_map = {}   # prefix_sum → first index
        prefix_sum = 0
        max_len = 0

        for i in range(len(nums)):
            prefix_sum += nums[i]

            # case 1: subarray from 0 → i
            if prefix_sum == k:
                max_len = i + 1

            # case 2: check if (prefix_sum - k) seen before
            if (prefix_sum - k) in prefix_map:
                length = i - prefix_map[prefix_sum - k]
                max_len = max(max_len, length)

            # store only first occurrence
            if prefix_sum not in prefix_map:
                prefix_map[prefix_sum] = i

        return max_len


# Test
nums = [10, 5, 2, 7, 1, 9]
k = 15
sol = Solution()
print(sol.longestSubarray(nums, k))  # Output: 4