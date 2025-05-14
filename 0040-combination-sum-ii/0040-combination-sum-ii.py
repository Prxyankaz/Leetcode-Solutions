class Solution(object):
    def f(self,index,arr,a,result,target):
        if target==0:
            result.append(list(a))
            return

        for i in range(index,len(arr)):
            if i>index and arr[i]==arr[i-1]:
                continue
            if  arr[i]>target:
                break
        
   
            a.append(arr[i])
            self.f(i+1,arr,a,result,target-arr[i])
            a.pop()
       

    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        result=[]
        self.f(0,sorted(candidates),[],result,target)
        return result