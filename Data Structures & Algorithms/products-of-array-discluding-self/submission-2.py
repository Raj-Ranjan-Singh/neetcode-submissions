class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if not nums:
            return nums
        if all(num==0 for num in nums) or nums.count(0)>1:
            return [0 for i in nums]
        prod_wz=1
        prod_woz=1
        for x in nums:
            prod_wz*=x
            if x!=0:
                prod_woz*=x
        for i in range(len(nums)):
            if nums[i]==0:
                nums[i]=prod_woz
            else:
                nums[i]=prod_wz//nums[i]
        return nums