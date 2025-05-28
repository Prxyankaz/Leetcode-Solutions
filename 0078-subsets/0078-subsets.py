class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        numrange=1<<len(nums)
        print(numrange)
        result=[]
        for i in range(numrange):
            l=[]
            for j in range(len(nums)):
                if (i& (1<<j)):
                    l.append(nums[j])
            result.append(l)
        return result