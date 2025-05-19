class Solution(object):
    def numberOfSubarrays(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        prefix_ones=0
        mpp={0:1}
        count=0
        for i in range(len(nums)):
            if nums[i]%2!=0:
                prefix_ones+=1
            if prefix_ones not in mpp:
                mpp[prefix_ones]=1
            else:
                mpp[prefix_ones]+=1
           
            if prefix_ones-k in mpp:
                count+=mpp[prefix_ones-k]
        print(mpp)
        return count
