class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        currentstreak=1
        maxstreak=1
        num_set=set(nums)
        if len(nums)==0:
            return 0
        for n in num_set:
            if n - 1 not in num_set:
                curr = n
                currentstreak = 1
                while curr + 1 in num_set:
                    curr += 1
                    currentstreak += 1
                maxstreak = max(maxstreak, currentstreak)
        return maxstreak
