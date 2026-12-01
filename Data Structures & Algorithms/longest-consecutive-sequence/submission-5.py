class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        n=len(nums)
        cnt=1
        if n==1:
            return cnt
        s=set(nums)
        curr=1
        for x in s:
            if x-1 in s:
                continue
            temp=x+1
            while(temp in s):
                curr+=1
                temp+=1
            cnt = max(curr,cnt)
            curr=1
        return cnt