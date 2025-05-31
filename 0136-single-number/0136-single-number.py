class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        res=0
        for i in nums:
            res^=i#xor of number with itself is 0
            print(res)
        return res