# -*- coding: utf-8 -*-
"""
Created on Wed Apr  8 21:10:36 2026
result = 0
        for num in nums:
            result ^= num
        return result


# Test
nums = [1, 2, 2, 4, 3, 1, 4]
sol = Solution()
print(sol.singleNumber(nums))  # Output: 3
@author: anamp
"""

class Solution:
    def singleNumber(self, nums):
        result = 0
        for num in nums:
            result ^= num
        return result


# Test
nums = [1, 2, 2, 4, 3, 1, 4]
sol = Solution()
print(sol.singleNumber(nums))  # Output: 3# Output: 3