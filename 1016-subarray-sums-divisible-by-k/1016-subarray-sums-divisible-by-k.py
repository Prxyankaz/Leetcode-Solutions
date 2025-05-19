class Solution(object):
    def subarraysDivByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        mpp = {0: 1}
        prefix = 0
        count = 0

        for i in range(len(nums)):
            prefix += nums[i]
            print("Prefix sum:", prefix)

            remainder = (prefix % k + k) % k  # handle negative remainders
            print("Remainder:", remainder)

            if remainder in mpp:
                count += mpp[remainder]

            mpp[remainder] = mpp.get(remainder, 0) + 1

        return count
