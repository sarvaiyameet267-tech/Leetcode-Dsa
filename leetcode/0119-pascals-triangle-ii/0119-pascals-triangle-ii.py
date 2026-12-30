class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        ans=[]
        i=rowIndex+1
        x=1
        for j in range(1,i+1):
            ans.append(x)
            x=x*(i-j)//j
        return ans