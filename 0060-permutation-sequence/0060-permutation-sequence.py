import math

class Solution(object):
    def getPermutation(self, n, k):
        nums = [str(i) for i in range(1, n + 1)]
        result = []
        k -= 1  # Convert to 0-based index

        for i in range(n, 0, -1):
            f = math.factorial(i - 1)
            index = k // f
            result.append(nums.pop(index))
            k %= f

        return ''.join(result)
