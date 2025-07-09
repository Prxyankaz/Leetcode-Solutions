class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        mpp=defaultdict(list)
        for i in strs:
            key=''.join(sorted(i))#sorted will return list so we are converting to string
            mpp[key].append(i)
        return list(mpp.values())