class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        N = len(nums)
        C1 = (N * (N+1)) / 2  -  sum(nums)
        C2 = (N * (N+1) * (2*N + 1)) / 6  - sum( num**2 for num in nums )
        
        m = (C1 + (C2 / C1)) / 2
        d = m - C1

        return [int(d), int(m)]