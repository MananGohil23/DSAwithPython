class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        occ = {}
        n = len(nums)
        for num in nums:
            occ[num] = occ.get(num, 0) + 1

        result = set()
        for num in nums:
            if occ.get(num) > n//3:
                result.add(num)

        return list(result)
        