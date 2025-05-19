class Solution(object):
    def subarraysDivByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        mpp={0:1}
        prefix=0
        count=0
        for i in range(len(nums)):
            prefix+=nums[i]
            print(prefix)
            if prefix%k in mpp:
                count+=mpp[prefix%k]

               
            if prefix%k not in mpp:
                mpp[prefix%k]=1
            else:
                mpp[prefix%k]+=1
 
        return count