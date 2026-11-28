class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        rn, mg = {}, {}
        for ch in ransomNote:
            rn[ch] = rn.get(ch, 0) + 1
        for ch in magazine:
            mg[ch] = mg.get(ch, 0) + 1

        for ch, need in rn.items():
            if mg.get(ch, 0) < need:
                return False
        return True