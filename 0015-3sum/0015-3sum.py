class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        i=0
        j=i+1
        k=len(nums)-1
        nums.sort()
        result=[]
        for i in range(len(nums)):
            j = i + 1
            k = len(nums) - 1
            while j<k:
                summ=nums[i]+nums[j]+nums[k]
                if summ==0:
                    if [nums[i],nums[j],nums[k]] not in result:
                        result.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                elif summ>0:
                    k-=1
                elif summ<0:
                    j+=1
                
        return result
