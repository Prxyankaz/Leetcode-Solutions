class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        mpp={0:1}
        prefix_sum=0
        count=0
        for i in range(len(nums)):
            prefix_sum+=nums[i]
            if prefix_sum-k in mpp:
                count+=mpp[prefix_sum-k]
            if prefix_sum in mpp:
                mpp[prefix_sum]+=1
            else:
                mpp[prefix_sum]=1
            
        return count