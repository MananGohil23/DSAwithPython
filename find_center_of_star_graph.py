class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges)
        arr = []
        for edge in edges:
            temp = edge
            arr += temp

        hm = {}
        for num in arr:
            hm[num] = hm.get(num, 0) + 1

        result = 0
        
        for key in hm.keys():
            if hm[key] == n:
                result = key

        return result 
        