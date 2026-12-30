class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans=[]
        for i in range(1,numRows+1):
            x=1
            row=[]
            for j in range(1,i+1):
                row.append(x)
                x=x*(i-j)//j
            ans.append(row)
        return ans