class Solution:
    def distinctDifferenceArray(self, nums: List[int]) -> List[int]:
        diff = []

        for i in range(len(nums)):
            pre = {}
            suf = {}
            for a in nums[:i+1]:
                pre[a] = pre.get(a, 0)
            for b in nums[i+1:]:
                suf[b] = suf.get(b, 0)
            diff.append(len(pre) - len(suf))

        return diff