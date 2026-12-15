class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        left, right = 0, ROWS * COLS - 1
        while left <= right:
            mid  = (left + right) // 2
            r, c = mid // COLS, mid % COLS
            print(mid, r, c)

            if matrix[r][c] == target:
                return True
            
            if matrix[r][c] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False