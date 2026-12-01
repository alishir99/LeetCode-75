class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        output = []
        while matrix: 
            output.extend(matrix.pop(0))
            matrix = list(zip(*matrix))[::-1]
        return output