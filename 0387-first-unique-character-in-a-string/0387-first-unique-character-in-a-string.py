from collections import Counter   
class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq=Counter(s)
        n=len(s)
        for ch in range(n):
            if freq[s[ch]]==1:
                return ch
        return -1     
        