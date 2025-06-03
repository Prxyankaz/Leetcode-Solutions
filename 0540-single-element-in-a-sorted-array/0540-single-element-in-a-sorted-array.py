class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums)==1:
            return nums[0]
        low=0
        mid=low+1
        high=len(nums)-1
        while low<=high:
            if nums[low]!=nums[mid]:
                return nums[low]
            low+=2
            mid+=2
            if nums[high]==nums[high-1]:
                high-=2
            else:
                return nums[high]
