class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left=0
        right=len(nums)-1
        x=-1
        y=-1
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                y=mid
                right=mid-1
            elif nums[mid]<target:
                left=mid+1
            else:
                right=mid-1
        left=0
        right=len(nums)-1
        x=-1
        while left<=right:
            mid=(left+right)//2
            if nums[mid]==target:
                x=mid
                left=mid+1
            elif nums[mid]<target:
                left=mid+1
            else:
                right=mid-1
        return[y,x]