class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        x=sorted(set(nums))
        if len(x)<3:
            return x[-1]
        else:
            return (x[-3])