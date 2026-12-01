class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if not nums:
            return nums
        if all(num==0 for num in nums):
            return nums
        n=len(nums)
        if n==1:
            return nums
        preProd={0:nums[0]}
        for i in range(1,n):
            preProd[i]=nums[i]*preProd[i-1]
        postProd={n-1:nums[n-1]}
        for i in range(n-2,-1,-1):
            postProd[i]=nums[i]*postProd[i+1]
        for i in range(n):
            nums[i]=preProd.get(i-1,1)*postProd.get(i+1,1)
        return nums