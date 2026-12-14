from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        charMap = Counter(s)
        for ch in t:
            if ch not in charMap:
                return False
            charMap[ch]-=1
        for _,val in charMap.items():
            if val!=0:
                return False
        return True