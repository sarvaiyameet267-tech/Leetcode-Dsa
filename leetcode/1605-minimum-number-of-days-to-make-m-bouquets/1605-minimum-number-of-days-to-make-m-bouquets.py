class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        day=0
        ans=0
        if m*k > len(bloomDay):
            return -1
        left=min(bloomDay)
        right=max(bloomDay)
        while left<=right:
            mid=(left+right)//2
            ba=0
            fl=0
            for day in bloomDay:
                if day<=mid:
                    fl+=1
                    day=mid
                    if fl==k:
                        ba+=1
                        fl=0
                elif day>mid:
                    fl=0
            if ba>=m:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans
