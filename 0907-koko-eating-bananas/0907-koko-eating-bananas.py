class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        import math
        result=0
        low=1
        high=max(piles)
        while low<=high:
            mid=(low+high)//2
            hour=0
            for j in range(len(piles)):
                if piles[j] < mid:
                    hour+=1
                else:
                    hour+=math.ceil(piles[j] / float(mid)) 
        
            if hour<=h:
                result=mid
                high=mid-1
            else:
                low=mid+1
        return result
            
