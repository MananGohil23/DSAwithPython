import re
from typing import List

class Solution:

  def replaceWords(self, dictionary: List[str], sentence: str) -> str:
    dictionary.sort(key=len)
    pattern = rf"\b({'|'.join(map(re.escape, dictionary))})\w*"
    return re.sub(pattern, r"\1", sentence)
