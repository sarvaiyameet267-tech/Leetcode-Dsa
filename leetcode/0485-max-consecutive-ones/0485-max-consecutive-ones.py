class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        b=0
        count=0
        for x in nums:
            if x==1:
                count+=1
                if count>b:
                    b=count
            else:
                count=0
        return b
            