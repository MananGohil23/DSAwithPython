class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hm = {}
        for num in nums:
            hm[num] = hm.get(num, 0) + 1

        arr = sorted(hm.items(), key=lambda item: -item[1])
        res = []
        for i in range(k):
            res.append(arr[i][0])
        return res
