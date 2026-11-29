# https://leetcode.com/problems/remove-element/
# Key idea: k = next spot for a good number; copy every non-val number to nums[k]. O(n) time, O(1) space.
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for x in nums:
            if x != val:
                nums[k] = x
                k += 1
        return k
