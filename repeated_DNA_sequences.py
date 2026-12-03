class Solution:
    def findRepeatedDnaSequences(self, s: str) -> list[str]:
        seq = {}
        for i in range(len(s)-9):
            seq[s[i:i+10]] = seq.get(s[i:i+10], 0) + 1
        
        return [k for k,v in seq.items() if v > 1]
        