# https://leetcode.com/problems/two-sum/
# Key idea: dictionary of number -> position; for each x, check if (target - x) is already in it. O(n) time, O(n) space.
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, x in enumerate(nums):
            need = target - x
            if need in seen:
                return [seen[need], i]
            seen[x] = i
