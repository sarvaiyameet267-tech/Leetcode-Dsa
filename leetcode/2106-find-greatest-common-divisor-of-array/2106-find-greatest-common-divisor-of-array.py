class Solution:
    def findGCD(self, nums: list[int]) -> int:
        x=max(nums)
        y=min(nums)
        bhai=0
        for i in range(1,y+1):
            if x%i==0 and y%i==0:
                bhai=i
        return bhai