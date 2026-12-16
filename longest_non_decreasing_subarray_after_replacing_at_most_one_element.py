class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        left = [1] * n   # longest non-decreasing run ending at i
        right = [1] * n  # longest non-decreasing run starting at i

        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)
        for i in range(n):
            a = left[i - 1] if i > 0 else 0
            b = right[i + 1] if i + 1 < n else 0
            if i > 0 and i + 1 < n and nums[i - 1] > nums[i + 1]:
                # No single value for nums[i] can bridge the two sides.
                ans = max(ans, a + 1, b + 1)
            else:
                # Replacement value can sit between nums[i-1] and nums[i+1].
                ans = max(ans, a + b + 1)

        return ans
