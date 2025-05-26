class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        def findfirst():
            start,end=0,len(nums)-1
            first=-1
            while start<=end:
                mid=(start+end)//2
                if nums[mid]<target:
                    start=mid+1
                else:
                    end=mid-1
                if nums[mid]==target:
                    first=mid
            return first

        def findlast():
            start,end=0,len(nums)-1
            last=-1
            while start<=end:
                mid=(start+end)//2
                if nums[mid]>target:
                    end=mid-1
                else:
                    start=mid+1
                if nums[mid]==target:
                    last=mid
            return last
            
        return [findfirst(),findlast()]
