class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        freq={}
        a=[]
        for x in nums:
            freq[x]=freq.get(x,0)+1
        for num,value in freq.items():
            if value>len(nums)//3:
                a.append(num)
        return a
                