class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_index = 0
        best_diff = float("inf")

        for i, x in enumerate(nums):
            prefix += x
            left_avg = prefix // (i + 1)
            if i < n - 1:
                right_avg = (total - prefix) // (n - 1 - i)
            else:
                right_avg = 0  # no elements after the last index
            diff = abs(left_avg - right_avg)
            if diff < best_diff:  # strict: keeps the smallest index on ties
                best_diff = diff
                best_index = i

        return best_index
