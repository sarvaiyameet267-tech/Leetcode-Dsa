class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        left=1
        right=max(nums)
        ans=0
        while left<=right:
            mid=(left+right)//2
            x=0
            for n in nums:
                x+=(n+mid-1)//mid
            if x<=threshold:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans
            
