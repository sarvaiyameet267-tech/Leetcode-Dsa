class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        p=[]
        n=[]
        ans=[]
        for i in range(len(nums)):
            if nums[i]<0:
                n.append(nums[i])
            else:
                p.append(nums[i])
        for i in range(0,len(p)):
            ans.append(p[i])
            ans.append(n[i])
        return ans
