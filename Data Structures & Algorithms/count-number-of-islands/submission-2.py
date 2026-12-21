class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        def traverse(i: int, j: int) -> int:
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or grid[i][j] != "1":
                return 0
            
            grid[i][j] = 0

            traverse(i - 1, j)
            traverse(i + 1, j)
            traverse(i, j - 1)
            traverse(i, j + 1)

            return 1
        
        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                islands += traverse(i, j)
        
        return islands