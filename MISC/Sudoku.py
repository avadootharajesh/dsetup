# isValidSudoku

def isValidSudoku(board):
    ans = set()

    for r in range(9):
        for c in range(9):
            k = board[r][c]
            if k != '.': continue
            if (
                k+'@r'+str(r) in ans or
                k+'@c'+str(c) in ans or
                k+'@b'+str(r//3)+str(c//3) in ans
            ): return False
            ans.add(k+'@r'+str(r))
            ans.add(k+'@c'+str(c))
            ans.add(k+'@b'+str(r//3)+str(c//3))
    return True


# Solve sudoku

def solveSudoku(board: list[list[str]]) -> None:
    def isValid(row: int, col: int, c: str) -> bool:
        for i in range(9):
            if (board[i][col] == c or board[row][i] == c or board[3 * (row // 3) + i // 3][3 * (col // 3) + i % 3] == c): return False
        return True
    
    def solve(s: int) -> bool:
        if s == 81: return True

        i = s // 9
        j = s % 9

        if board[i][j] != '.': return solve(s + 1)

        for c in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
            if isValid(i, j, c):
                board[i][j] = c
                if solve(s + 1): return True
                board[i][j] = '.'

        return False

    solve(0)