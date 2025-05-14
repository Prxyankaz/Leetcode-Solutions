class Solution(object):
    def findSubarrays(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        s=float('-inf')
        res=[]
        for i in range(len(nums)-1):
            sub=[]
            for j in range(i,i+2):
                sub.append(nums[j])
                
            
            res.append(sub)
        s=set()
        for i in res:
            if sum(i) in s:
                return True
            else:
                s.add(sum(i))
        
        return False