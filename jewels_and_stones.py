class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        hm = {}
        for j in jewels:
            hm[j] = hm.get(j, 0)

        for s in stones:
            if s in hm.keys():
                hm[s] += 1
        
        return sum(list(hm.values()))
        