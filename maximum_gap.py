class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        if len(nums) <= 1:
            return 0

        max_diff = 0

        nums.sort() 
        
        for i in range(len(nums)-1):
            diff = nums[i+1]-nums[i]
            max_diff = max(diff , max_diff)

        return max_diff

        