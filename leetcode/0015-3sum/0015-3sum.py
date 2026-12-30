class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans=[]
        for i in range(0,len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            else:
                left=i+1
                right=len(nums)-1
                while left<right:
                    total=nums[left]+nums[i]+nums[right]
                    if total<0:
                        left+=1
                    elif total>0:
                        right-=1
                    else:
                        ans.append([nums[left],nums[i],nums[right]])
                        left += 1
                        right -= 1
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
        return ans