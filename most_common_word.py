import re
from collections import Counter


class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        # Lowercase and split on any non-letter character.
        words = re.findall(r"[a-z]+", paragraph.lower())

        banned_set = {w.lower() for w in banned}
        counts = Counter(w for w in words if w not in banned_set)

        return max(counts, key=counts.get)
