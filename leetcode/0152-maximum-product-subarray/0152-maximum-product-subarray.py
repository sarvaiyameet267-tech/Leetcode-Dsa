class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        st=1
        end=1
        ans=float('-inf')
        n=len(nums)
        for i in range(n):
            st*=nums[i]
            end*=nums[n-1-i]
            ans=max(ans,st,end)
            if st==0:
                st=1
            elif end==0:
                end=1
        return ans