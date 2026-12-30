class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        n=len(nums)
        ans=[]
        for i in range(n-3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i+1,n-2):
                if j>i+1 and nums[j]==nums[j-1]:
                    continue
                else:
                    left=j+1
                    right=n-1
                    while left<right:
                        if target>nums[left]+nums[i]+nums[j]+nums[right]:
                            left+=1
                        elif target<nums[left]+nums[i]+nums[j]+nums[right]:
                            right-=1
                        else:
                            ans.append([nums[left],nums[i],nums[j],nums[right]])
                            left+=1
                            right-=1
                            while left<right and nums[left]==nums[left-1]:
                                left+=1
        return ans
