# https://leetcode.com/problems/majority-element/
# Key idea: count each number in a dictionary; return as soon as a count is above n // 2. O(n) time, O(n) space.
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}
        for x in nums:
            if x in count:
                count[x] = count[x] + 1
            else:
                count[x] = 1
            if count[x] > len(nums) // 2:
                return x
