class Solution(object):
    def f(self,index,arr,a,target,result):
        if target==0:
            result.append(list(a))
            return 
        if index>=len(arr) or target < 0:
            return 
        if arr[index]<=target:
            a.append(arr[index])
            self.f(index,arr,a,target-arr[index],result)
            a.pop()

        self.f(index+1,arr,a,target,result)


    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        result=[]
        self.f(0,candidates,[],target,result)
        return result