class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        exp_heights = sorted(heights)
        res = 0
        for i in range(len(heights)):
            if exp_heights[i] != heights[i]:
                res += 1

        return res
