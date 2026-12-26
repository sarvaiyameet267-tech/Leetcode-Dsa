class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        x=0
        for n in stones:
            if n in jewels:
                x+=1
        return x