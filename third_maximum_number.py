class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = set(nums)
        nums = sorted(nums)

        if len(nums) < 3:
            return max(nums)
        
        
        return list(nums)[len(nums)-3]