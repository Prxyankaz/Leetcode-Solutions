class Solution:
    def calculate(self, s: str) -> int:
        res=0
        cur=0
        sign=1#initial sign value is positive
        stack=[]
        for char in s:
            if char.isdigit():
                cur=cur*10+int(char)
            elif char in ['+','-']:
                res+= sign*cur 
                sign=1 if char=='+' else -1
                cur=0
            elif char=='(':
                stack.append(res)
                stack.append(sign)
                sign=1
                res=0
            elif char==")":
                res+=cur*sign#last value inside bracket is added
                res*=stack.pop()#prev sign 
                res+=stack.pop()#prev result
                cur=0
        return res+sign*cur



