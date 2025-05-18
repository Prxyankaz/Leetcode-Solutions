class NumArray(object):

    def __init__(self, nums):
        """
        :type nums: List[int]
        """
        self.nums=nums
        self.prefix=[self.nums[0]]
        for i in range(1,len(self.nums)):
            self.prefix.append(self.prefix[i-1]+self.nums[i])
        
    

    def sumRange(self, l, r):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        if l==0:
            return self.prefix[r]
        else:
            return self.prefix[r]-self.prefix[l-1]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)