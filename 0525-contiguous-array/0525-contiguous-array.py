class Solution(object):
    def findMaxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        zeroes=0
        ones=0
        mpp={}
        count=0
        for i in range(len(nums)):
            if nums[i]==1:
                ones+=1
            if nums[i]==0:
                zeroes+=1
            diff=ones-zeroes
            if diff==0:
                count=max(count,len(nums[:i])+1)
            if diff not in mpp:
                mpp[diff]=i
            count=max(count,i-mpp[diff])

        return count