import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return True
        alphanum=r'[^a-zA-Z0-9]'
        s=re.sub(alphanum, '', s).lower()
        n=len(s);i=0;j=n-1
        while(i<j):
            if s[i]!=s[j]:
                return False
            i+=1;j-=1
        return True