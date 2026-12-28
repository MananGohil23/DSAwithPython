class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        hm = {}
        for s in strs:
            hm["".join(sorted(s))] = hm.get("".join(sorted(s)), []) + [s]

        return list(hm.values())
            
