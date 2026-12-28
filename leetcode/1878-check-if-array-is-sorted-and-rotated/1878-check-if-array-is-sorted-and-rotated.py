class Solution:
    def check(self, nums: list[int]) -> bool:
        n=len(nums)
        def helper(i,drop):
            if drop>1:
                return False
            if i == n:
                return True
            if nums[i] > nums[(i + 1)%n]:
                drop+=1
            return helper(i + 1,drop)
        return helper(0,0)