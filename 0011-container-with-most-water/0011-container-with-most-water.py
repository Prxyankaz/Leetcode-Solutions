class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        i=0
        j=len(height)-1
        maxx=0

        while j>i:
            if height[i]<height[j]:
                if height[i]*(j-i) > maxx:
                    maxx=height[i]*(j-i)
                i+=1
            if height[i]>height[j]:
                if height[j]*(j-i) > maxx:
                    maxx=height[j]*(j-i) 
                j-=1
            if height[i]==height[j]:
                if height[j]*(j-i) > maxx:
                    maxx=height[j]*(j-i) 
                i+=1
                
        return maxx
                