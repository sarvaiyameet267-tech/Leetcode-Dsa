class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        x=-1
        for i in range(len(nums)-1,0,-1):
            if nums[i]>nums[i-1]:
                x=i-1
                break
        if x!=-1:
            for i in range(len(nums)-1,x,-1):
                if nums[x]<nums[i]:
                    nums[x],nums[i]=nums[i],nums[x]
                    break
        nums[x + 1:] = nums[x + 1:][::-1]