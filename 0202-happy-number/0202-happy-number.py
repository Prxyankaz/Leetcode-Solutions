class Solution(object):
    def nextt(self, n):
        summ = 0
        while n > 0:
            rem = n % 10
            summ += rem * rem
            n = n // 10  # Fixed integer division
        return summ

    def isHappy(self, n):
        slow=n
        fast=self.nextt(n)
        
        while fast != 1 and slow!=fast:
            slow=self.nextt(slow)
            fast=self.nextt(self.nextt(fast))
        return fast == 1
