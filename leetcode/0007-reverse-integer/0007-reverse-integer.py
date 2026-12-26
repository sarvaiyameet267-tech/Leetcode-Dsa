class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            s = str(x)[1:][::-1]  
            if len(s) == 10 and s > "2147483648":
                return 0
            return -int(s)
        else:
            s = str(x)[::-1]
            if len(s) == 10 and s > "2147483647":
                return 0
            return int(s)