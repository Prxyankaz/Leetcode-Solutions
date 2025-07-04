class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        '''
        #TC - O(N)
        #SC- O(N)
        set1=set(nums)
        m=0
        while m<len(nums):
            if m in set1:
                m=m+1
            else:
                break
        return m
        '''
        #TC - O(N)
        #SC- O(1)
        n=len(nums)
        expected=n*(n+1)//2
        actual=sum(nums)
        return expected-actual