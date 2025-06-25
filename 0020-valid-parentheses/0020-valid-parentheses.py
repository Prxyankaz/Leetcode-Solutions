class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)==1 or len(s)%2!=0:
            return False
        stack=[]
        mpp={']':'[',')':'(','}':'{'}
        for i in s:
            if i in mpp:
                if stack:
                    top=stack.pop()
                    if mpp[i]!=top:
                        return False
                else:
                    return False

            else:
                stack.append(i)
        return not stack
