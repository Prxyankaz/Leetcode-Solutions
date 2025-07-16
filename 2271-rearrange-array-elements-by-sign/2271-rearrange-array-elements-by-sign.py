class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        i = 0  # Even index for positives
        j = 1  # Odd index for negatives
        for num in nums:
            if num>0:
                res[i]=num
                i+=2
            else:
                res[j]=num
                j+=2
        return res