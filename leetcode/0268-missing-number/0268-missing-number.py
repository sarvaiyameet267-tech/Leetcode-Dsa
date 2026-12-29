class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        x=n*(n+1)/2
        return int(x-sum(nums))