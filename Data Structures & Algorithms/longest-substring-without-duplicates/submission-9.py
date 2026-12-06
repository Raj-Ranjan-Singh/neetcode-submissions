class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        n=len(s)
        if n==1:
            return 1
        i=0;j=i+1;res=1;chars={s[0]}
        while(i<j<n):
            while(s[j] in chars):
                chars.remove(s[i])
                i+=1
            chars.add(s[j])
            res = max(res,len(chars))
            j+=1
        return res