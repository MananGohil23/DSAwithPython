class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefix_sum = 0
        longest = 0

        seen = {0: -1}

        for i in range(len(nums)):
            if nums[i] == 0:
                prefix_sum -= 1
            else:
                prefix_sum += 1

            if prefix_sum in seen:
                longest = max(longest, i - seen[prefix_sum])
            else:
                seen[prefix_sum] = i

        return longest