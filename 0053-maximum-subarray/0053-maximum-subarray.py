class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        curmax=nums[0]
        maxx=nums[0]
        for i in range(1,len(nums)):
            curmax=max(nums[i],curmax+nums[i])
            if curmax>maxx:
                maxx=curmax
        return maxx
