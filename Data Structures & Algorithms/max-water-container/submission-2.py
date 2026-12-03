class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n=len(heights)
        if n==2 and 0 in heights:
            return 0
        maxProd=1;i=0;j=n-1
        while(i<j):
            maxProd = max(maxProd, (j-i)*min(heights[i],heights[j]))
            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1
        return maxProd