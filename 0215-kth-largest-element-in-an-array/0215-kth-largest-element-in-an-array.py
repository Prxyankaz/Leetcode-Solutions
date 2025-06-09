class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
       
        import heapq#by default python's heapq is min heap
        pq=[-i for i in nums]
        heapq.heapify(pq)
        for _ in range(k-1):
            heapq.heappop(pq)
        return -pq[0]
    