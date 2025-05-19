class Solution(object):
    def helper(self,arr,a,index,result):
        result.append(list(a))
        for i in range(index,len(arr)):
            if i>index and arr[i]==arr[i-1]:
                continue
            a.append(arr[i])
            self.helper(arr,a,i+1,result)
            a.pop()
        
        
        
    def subsetsWithDup(self, nums):
        nums.sort()  # Sort to handle duplicates
        result=[]
        self.helper(nums, [], 0, result)
        return result
