class Solution(object):
    def isValid(self, s):
        stack=[]
        map={')':'(',']':'[','}':'{'}
        for i in s:
            if len(s)==1 or len(s)%2!=0:
                return False
            if i in map:
                if stack:
                    top=stack.pop()
                    if map[i]!=top:
                        return False
                else:
                    return False
            else:
                
                stack.append(i)
        return not stack
        """
        :type s: str
        :rtype: bool
        """
        