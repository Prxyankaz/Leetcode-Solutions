class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resCount = 0

        for l in range(len(s)):
            # Odd-length palindrome (center at l)
            i = l
            j = l
            while i >= 0 and j < len(s) and s[i] == s[j]:
                if (j - i + 1) > resCount:
                    res = s[i:j+1]
                    resCount = j - i + 1
                i -= 1
                j += 1

            # Even-length palindrome (center between l and l+1)
            i = l
            j = l + 1
            while i >= 0 and j < len(s) and s[i] == s[j]:
                if (j - i + 1) > resCount:
                    res = s[i:j+1]
                    resCount = j - i + 1
                i -= 1
                j += 1

        return res
