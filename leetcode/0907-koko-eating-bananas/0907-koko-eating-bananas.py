class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left=1
        right=max(piles)
        ans=0
        while left<=right:
            mid=(left+right)//2
            x=0
            for pile in piles:
                x+=(pile+mid-1)//mid
            if x<=h:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans
