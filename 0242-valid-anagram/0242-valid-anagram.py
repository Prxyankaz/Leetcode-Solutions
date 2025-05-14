class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        l=list(s)
        l1=list(t)
        if sorted(l)==sorted(t):
            return True
        return False