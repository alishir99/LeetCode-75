class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        row, col = len(grid), len(grid[0])
        def dfs(r, c): 
            if r <0 or r>=row or c<0 or c>=col or grid[r][c] == 0: 
                return 1
            if grid[r][c]==2:
                return 0
            grid[r][c] = 2
            return dfs(r-1, c) + dfs(r+1,c) + dfs(r, c-1)+dfs(r,c+1)
        perim = 0
        for r in range(row): 
            for c in range(col): 
                if grid[r][c]==1: 
                    return dfs(r,c)
                   
            