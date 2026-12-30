class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hm = {}
        for s in arr:
            hm[s] = hm.get(s, 0) + 1
        
        dist = [x for x in hm.keys() if hm[x] == 1]
        if k > len(dist):
            return ''
        else:
             return dist[k-1]