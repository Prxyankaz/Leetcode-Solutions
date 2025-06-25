class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mpp={0:1}
        count=0
        presum=0
        for i in range(len(nums)):
            presum+=nums[i]
            if presum-k in mpp:
                count+=mpp[presum-k]
            if presum in mpp:
                mpp[presum]+=1
            else:
                mpp[presum]=1
        return count