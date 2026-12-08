class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if not s:
            return 0
        if len(s)==1:
            return 1
        n=len(s);res=0;arr=[0]*26;i=0;j=i+1;maxf=1;maxChar=s[i]
        arr[ord(s[i])-ord('A')]=1
        while(j<n):
            arr[ord(s[j])-ord('A')]+=1
            maxf=max(maxf,arr[ord(s[j])-ord('A')])
            changes=(j-i+1)-maxf
            while(changes>k and i<j):
                arr[ord(s[i])-ord('A')]-=1
                for freq in arr:
                    maxf=max(freq,maxf)
                i+=1
                changes=(j-i+1)-maxf
            res=max(res,j-i+1)
            j+=1
        return res