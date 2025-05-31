class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        if dividend==-2147483648 and divisor==-1:
            return 2147483647
        if dividend==divisor:
            return 1
        sign=True
        if (dividend>=0 and divisor<0) or (dividend<0 and divisor>=0):
            sign=False
        n=abs(dividend)
        d=abs(divisor)
        ans=0
        while n>=d:
            count=0
            while (d<<count+1)<= n: # d*2^(count+1)
                count+=1
            ans+=1<<count #2^conut
            n=n-(d<<count)#d*2^count

        if (ans>=1<<31 and sign==True):
            return 1<<31
        if (ans>=1<<31 and sign==False):
            return -(1<<31)   
        if not sign:
            return -ans
        return ans

        