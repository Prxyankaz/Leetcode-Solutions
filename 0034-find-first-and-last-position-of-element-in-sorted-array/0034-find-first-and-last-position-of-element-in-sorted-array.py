class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def firstIndex(nums,target):
            low=0
            high=len(nums)-1
            fst=-1
            while low<=high:
                mid=(low+high)//2
                if nums[mid]<target:
                    low=mid+1
                else:
                    high=mid-1
                if nums[mid]==target:
                    fst=mid
            return fst
        def lastIndex(nums,target):
            low=0
            high=len(nums)-1
            lst=-1
            while low<=high:
                mid=(low+high)//2
                if nums[mid]>target:
                   high=mid-1
                else:
                    low=mid+1
                if nums[mid]==target:
                    lst=mid
            return lst

        first=firstIndex(nums,target)
        last=lastIndex(nums,target)
        return [first,last]