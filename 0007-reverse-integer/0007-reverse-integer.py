class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        res=abs(x)
        rev=0
        while res>0:
            k=res%10
            rev+=k*10**(len(str(res))-1)
            res=res/10

        if rev>(2**31-1) or rev<-2**31:
            return 0
        if x<0:
            return 0-rev
        else:
            return rev