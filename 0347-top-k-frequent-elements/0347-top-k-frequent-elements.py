class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        from collections import Counter
        import heapq
        mpp=Counter(nums)
        min_heap=[]
        for num,freq in mpp.items():
            heapq.heappush(min_heap,(freq,num))#push freq first so that heap tree will be built on frequency
            if len(min_heap)>k:
                heapq.heappop(min_heap)
        return [num for freq,num in min_heap]
    