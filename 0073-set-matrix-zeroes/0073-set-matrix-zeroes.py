class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        row = len(matrix)
        col = len(matrix[0])
        zero_row = []
        zero_col = []
        for i in range(row): 
            for j in range(col): 
                if matrix[i][j] == 0: 
                    zero_row.append(i)
                    zero_col.append(j)
        for i in zero_row: 
            matrix[i] = [0]*col
        for j in zero_col: 
            for i in range(row): 
                matrix[i][j] = 0
        