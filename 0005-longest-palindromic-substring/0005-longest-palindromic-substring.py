class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        #O(N^2)
        res=""
        resCount=0
        for i in range(len(s)):
            #odd length
            l,r=i,i
            while l>=0 and r<len(s) and s[l]==s[r]:
                if (r-l+1)>resCount:
                    res=s[l:r+1]
                    resCount=r-l+1
                l-=1
                r+=1
        for i in range(len(s)):
            #even length
            l,r=i,i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                if (r-l+1)>resCount:
                    res=s[l:r+1]
                    resCount=r-l+1
                l-=1
                r+=1
        return res
