class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        freq = {}
        for x in s:
            freq[x] = freq.get(x, 0) + 1

        for y in t:
            if y not in freq or freq[y] == 0:
                return False
            freq[y] -= 1

        return True