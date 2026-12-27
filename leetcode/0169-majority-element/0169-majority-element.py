class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq={}
        for n in nums:
            freq[n]=freq.get(n,0)+1
        maxl=0
        maxnumber=0
        for number,value in freq.items():
            if maxl<value:
                maxnumber=number
                maxl=value
        return maxnumber

