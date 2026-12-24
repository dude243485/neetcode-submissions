class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hashSet = set();
        for i in range(len(nums)):
            if nums[i] in hashSet:
                return nums[i]
            hashSet.add(nums[i])
            


        