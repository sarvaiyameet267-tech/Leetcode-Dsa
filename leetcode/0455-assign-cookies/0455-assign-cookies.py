class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        child=0
        coke=0
        while child<len(g) and coke<len(s):
            if g[child]<=s[coke]:
                child+=1
            coke+=1
        return child