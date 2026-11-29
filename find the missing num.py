"""Find missing number
Subscribe to TUF+

Hints
Company
Given an integer array of size n containing distinct values in the range from 0 to n (inclusive), return the only number missing from the array within this range
"""
class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        expected = n*(n+1) // 2
        actual = sum(nums)
        return expected - actual


#test 
nums = [ 0,2,3,1,4]
sol = Solution()
print(sol.missingNumber(nums))
        