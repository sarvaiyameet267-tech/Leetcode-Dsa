class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        miss=len(nums)
        for i in range(0,len(nums)):
            miss+= i-nums[i]
        return miss