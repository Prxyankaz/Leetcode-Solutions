class Solution(object):
    def minBitFlips(self, start, goal):
        """
        :type start: int
        :type goal: int
        :rtype: int
        """
        xor_res=start ^ goal
        ans=0
        while xor_res>0:
            ans+=xor_res&1
            print(xor_res)
            xor_res>>=1

        
        return ans
