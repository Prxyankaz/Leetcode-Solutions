class Solution(object):

    def helper(self,nums,a,index,result):
        if index>=len(nums):
            result.append(list(a))
            return

        a.append(nums[index])
        self.helper(nums,a,index+1,result)
        a.pop()
        self.helper(nums,a,index+1,result)

    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result=[]
        self.helper(nums,[],0,result)
        return result