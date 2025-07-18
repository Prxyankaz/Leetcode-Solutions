class Solution:
    def checkValidString(self, s: str) -> bool:
        minn = 0  # minimum number of open brackets
        maxx = 0  # maximum number of open brackets

        for ch in s:
            if ch == '(':
                minn += 1
                maxx += 1
            elif ch == ')':
                minn -= 1
                maxx -= 1
            else:  # ch == '*'
                minn -= 1   # assume '*' is ')'
                maxx += 1   # assume '*' is '('

            if maxx < 0:
                return False  # too many ')' at any point

            if minn < 0:
                minn = 0  # can't have negative min open

        return minn == 0
