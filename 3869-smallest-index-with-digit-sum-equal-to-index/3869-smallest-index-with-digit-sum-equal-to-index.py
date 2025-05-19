class Solution(object):
    def getsum(self,n):
        summ=0
        while n>0:
            rem=n%10
            summ+=rem
            n=n/10
            
        return summ
            
        
    def smallestIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in range(len(nums)):
            if self.getsum(nums[i])==i:
                return i
        return -1
        