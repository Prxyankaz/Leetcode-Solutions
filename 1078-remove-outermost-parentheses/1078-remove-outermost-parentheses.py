class Solution(object):
    def removeOuterParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """

        stack=[]
        k=""
        res=[]
        for i in s:
            if i=="(":
                stack.append(i)
                k+="("
            elif i==")":
                stack.pop()
                k+=")"
            if len(stack)==0:
                res.append(k)
                k=""
        
        result=""
        for i in res:
            result+=i[1:len(i)-1]
        return result