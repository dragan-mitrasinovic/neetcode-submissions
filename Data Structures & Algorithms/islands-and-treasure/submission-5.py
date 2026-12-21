class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        queue = deque()

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    queue.append((i, j))

        while queue:
            i, j = queue.popleft()

            for di, dj in dirs:
                if 0 <= (i + di) < ROWS and 0 <= (j + dj) < COLS and grid[i + di][j + dj] == 2147483647:
                    grid[i + di][j + dj] = grid[i][j] + 1
                    queue.append((i + di, j + dj))