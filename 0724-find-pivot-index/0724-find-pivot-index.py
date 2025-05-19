class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prefix=[nums[0]]
        n=len(nums)
        for i in range(1,n):
            prefix.append(nums[i]+prefix[i-1])
        for i in range(0,n):
            if i==0:
                if 0==prefix[n-1]-prefix[i]:
                    return i
            else:
                if prefix[i-1]==prefix[n-1]-prefix[i]:
                    return i
        return -1