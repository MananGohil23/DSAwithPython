class Solution:
    def countValidSubarrays(self, nums: list[int]) -> int:
        n = len(nums)

        # Each valid subarray is the range between two consecutive
        # occurrences of some value, so total = sum(freq - 1) = n - distinct.
        velnoratis = nums
        return n - len(set(velnoratis))
