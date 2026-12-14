class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freqMap={}
        for x in nums:
            if x in freqMap:
                return True
            freqMap[x] = 1
        return False