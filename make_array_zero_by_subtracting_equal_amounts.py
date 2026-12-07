class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        # One operation can zero out exactly one distinct positive value
        # (pick x = the current smallest positive value).
        return len({x for x in nums if x > 0})
