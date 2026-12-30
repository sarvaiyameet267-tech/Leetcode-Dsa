class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        ans=[]
        while matrix:
            ans+=list(matrix.pop(0))
            matrix=list(zip(*matrix))[::-1]
        return ans
        