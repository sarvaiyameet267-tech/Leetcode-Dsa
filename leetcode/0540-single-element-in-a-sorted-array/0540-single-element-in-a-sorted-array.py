class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        left=0
        right=len(nums)-2
        if len(nums)==1:
            return nums[0]
        if nums!=nums:
            return nums
        if nums[len(nums)-1]!=nums[len(nums)-2]:
            return nums[len(nums)-1]
        while left<=right:
            mid=(left+right)//2
            if nums[mid]!=nums[mid-1] and nums[mid]!=nums[mid+1]:
                return nums[mid]
            elif (mid%2==1 and nums[mid]==nums[mid-1]) or (mid % 2 == 0 and nums[mid] == nums[mid + 1]):
                left=mid+1
            else:
                right=mid-1
