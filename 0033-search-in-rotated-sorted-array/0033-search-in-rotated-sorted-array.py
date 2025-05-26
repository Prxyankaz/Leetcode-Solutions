class Solution(object):
    def search(self, n, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums=sorted(n)
        start=0
        end=len(nums)-1

        while start<=end:
            mid=(start+end)//2
            if nums[mid]>target:
                end=mid-1
            elif nums[mid]<target:
                start=mid+1
            else:
                return n.index(target)
        return -1
                

            


