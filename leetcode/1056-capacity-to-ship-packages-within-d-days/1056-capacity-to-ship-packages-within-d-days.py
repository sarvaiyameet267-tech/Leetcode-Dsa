class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left=max(weights)
        right=sum(weights)
        ans=0
        while left<=right:
            mid=(left+right)//2
            x=0
            day=1
            for n in weights:
                if x+n>mid:
                    day+=1
                    x=n
                else:
                    x+=n
            if day<=days:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans
