class Solution(object):
    def longestPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: int
        """
        count = 0
        mpp = {}
        freq = {}

        for i in words:
            if i[0] == i[1]:
                if i in mpp:
                    mpp[i] += 1
                else:
                    mpp[i] = 1
            else:
                if i in freq:
                    freq[i] += 1
                else:
                    freq[i] = 1

        # Handle reversible (non-palindromic) pairs
        used = set()
        for word in freq:
            rev = word[::-1]
            if rev in freq and word not in used and rev not in used:
                pairs = min(freq[word], freq[rev])
                count += pairs * 4
                used.add(word)
                used.add(rev)

        # Handle palindromic pairs
        c = 0
        center_added = False
        for i in mpp:
            if mpp[i] % 2 == 0:
                c += mpp[i] * 2
            else:
                c += (mpp[i] - 1) * 2
                center_added = True  # one can go in the center

        if center_added:
            return count + c + 2
        else:
            return count + c
