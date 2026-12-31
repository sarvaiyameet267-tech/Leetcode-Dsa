class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        freq={}
        n=len(grid)
        r=-1
        miss=-1
        for row in grid:
            for x in row:
                freq[x]=freq.get(x,0)+1
        for num in range(1,n*n+1):
            if freq.get(num,0)>1:
                r=num
            elif freq.get(num,0)==0:
                miss=num
        return [r,miss]

