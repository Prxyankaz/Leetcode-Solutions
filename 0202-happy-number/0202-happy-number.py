class Solution(object):
    def nextt(self, n):
        summ = 0
        while n > 0:
            rem = n % 10
            summ += rem * rem
            n = n // 10  # Fixed integer division
        return summ

    def isHappy(self, n):
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = self.nextt(n)
        return n == 1
