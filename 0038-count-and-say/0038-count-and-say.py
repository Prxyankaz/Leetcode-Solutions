class Solution:
    from collections import Counter

    def countAndSay(self, n: int) -> str:
        if n==1:
            return "1"
        k=self.countAndSay(n-1)
        res=""
        i=0
        j=i+1
       
        i = 0
       
        while i < len(k):
            count = 1
            while i + 1 < len(k) and k[i] == k[i + 1]:
                i += 1
                count += 1
            res += str(count) + k[i]
            i += 1
            
        return res
            

