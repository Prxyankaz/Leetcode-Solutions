class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        l,r=0,0
        length=0
        s1=set()
        while r<len(s):
            if s[r] not in s1:
                print("hi")
                s1.add(s[r])

                r+=1
            else:
                s1.remove(s[l])
                l+=1
            length=max(length,r-l)
        return length