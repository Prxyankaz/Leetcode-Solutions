class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i=0
        if len(nums)==1:
            return nums[0]
        while i+2<len(nums):
            if nums[i]!=nums[i+1]:
                return nums[i]
            i+=2
        return nums[i]