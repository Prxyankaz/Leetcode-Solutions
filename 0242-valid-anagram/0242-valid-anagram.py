class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        l=list(t)
        length=len(s)
        if length==len(t):

            for i in range(0,length):
                if s[i] in l:
                    k=l.index(s[i])
                    l.pop(k)
            if len(l) == 0:
                return True
        return False