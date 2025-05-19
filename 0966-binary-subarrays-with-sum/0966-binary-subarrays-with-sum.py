class Solution(object):
    def numSubarraysWithSum(self, nums, goal):
        """
        :type nums: List[int]
        :type goal: int
        :rtype: int
        """
        prefix=0
        mpp={0:1}
        count=0
        for i in range(len(nums)):
            if nums[i]==1:
                prefix+=nums[i]
            if prefix-goal in mpp:
                count+=mpp[prefix-goal]
            
            if prefix in mpp:
                mpp[prefix]+=1
            else:
                mpp[prefix]=1
            
        return count