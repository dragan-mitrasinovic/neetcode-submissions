class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        def traverse(i: int, j: int) -> int:
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or grid[i][j] == 0:
                return 0
            
            area = 1
            grid[i][j] = 0

            area += traverse(i + 1, j)
            area += traverse(i - 1, j)
            area += traverse(i, j + 1)
            area += traverse(i, j - 1)

            return area
        
        max_area = 0
        for i in range(ROWS):
            for j in range(COLS):
                max_area = max(max_area, traverse(i, j))
        
        return max_area