class Solution(object):
    def f(self,arr,mpp,a,result):
        if len(a)==len(arr):
            result.append(list(a))
            return

        for i in range(len(arr)):
            if mpp[i]==False:
                a.append(arr[i])
                mpp[i]=True
                self.f(arr,mpp,a,result)     
                a.pop()
                mpp[i]=False
            
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result=[]
        mpp={}
        for i in range(len(nums)):
            mpp[i]=False
      
        self.f(nums,mpp,[],result)
        return result