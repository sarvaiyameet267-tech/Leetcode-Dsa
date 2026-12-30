class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        zr=set()
        zc=set()
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j]==0:
                    zr.add(i)
                    zc.add(j)
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i in zr or j in zc:
                    matrix[i][j]=0
                    

                