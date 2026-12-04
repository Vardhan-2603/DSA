class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magazine=list(map(str,magazine))
        for ch in ransomNote:
            if ch not in magazine:
                return False
            magazine.remove(ch)    
        return True