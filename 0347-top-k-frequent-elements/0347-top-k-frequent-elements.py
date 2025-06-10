class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        mpp={}
        for i in range(len(nums)):
            if nums[i] in mpp:
                mpp[nums[i]]+=1
            else:
                mpp[nums[i]]=1
        result=[]
        for i in range(k):
            mostfreq=max(mpp,key=mpp.get)
            result.append(mostfreq)
            del mpp[mostfreq]
        return result