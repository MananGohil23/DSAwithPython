class Solution:
    def firstUniqChar(self, s: str) -> int:
        letters = {}
        for ch in s:
            if ch in letters:
                letters[ch] += 1
            else:
                letters[ch] = 1
        
        unique = [k for k,v in letters.items() if v == 1]
        
        if len(unique) == 0:
            return -1

        return s.index(unique[0])
        