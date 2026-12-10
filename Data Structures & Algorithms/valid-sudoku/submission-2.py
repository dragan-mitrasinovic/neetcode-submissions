class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set) # row to elements in the row
        cols = defaultdict(set) # col to elements in the col
        squares = defaultdict(set) # (row, col) to elements in square

        for row in range(9):
            for col in range(9):
                if board[row][col] == ".":
                    continue
                
                num = board[row][col]
                if num in rows[row] or num in cols[col] or num in squares[(row // 3, col // 3)]:
                    return False
                
                rows[row].add(num)
                cols[col].add(num)
                squares[(row // 3, col // 3)].add(num)
        
        return True