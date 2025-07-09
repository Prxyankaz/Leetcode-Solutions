class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        mpp=defaultdict(list)
        for words in strs:
            count=[0]*26
            for c in words:
                count[ord(c)-ord('a')]+=1
            mpp[tuple(count)].append(words)
        return list(mpp.values())