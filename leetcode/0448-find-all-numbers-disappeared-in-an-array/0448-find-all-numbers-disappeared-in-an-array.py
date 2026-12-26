class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        numss=set(nums)
        missing = []
        for i in range(1, n + 1):
            if i not in numss:
                missing.append(i)
        return missing
