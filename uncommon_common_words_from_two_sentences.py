class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        hm = {}
        for s in s1.split():
            hm[s] = hm.get(s, 0) + 1

        for s in s2.split():
            hm[s] = hm.get(s, 0) + 1

        return [x for x in hm.keys() if hm[x] == 1]
