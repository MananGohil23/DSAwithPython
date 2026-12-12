class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        product = 1
        nums.sort(key=lambda x: abs(x))
        n = len(nums)
        replace = min((num for num in nums[n - 3 :]), key=lambda x: abs(x))
        for num in nums[n - 3 :]:
            product *= num

        if replace == 0:
            return abs(nums[n - 1] * nums[n - 2] * (10**5))
        else:
            return abs((product * (10**5)) // replace)
