# NQueens

def solveNQueens(n: int) -> list[list[int]]:
    board = []
    numberofSolutions = 0
    columns = [False]*n
    diagonal = [False]*(2*n-1)
    antiDiagonal = [False]*(2*n-1)
    
    def backtrack(row, string):
        if row == n:
            nonlocal numberofSolutions
            numberofSolutions += 1
            board.append(string)
            return
        
        for col in range(n):
            if not columns[col] and not diagonal[row-col] and not antiDiagonal[row+col]:
                columns[col] = diagonal[row+col] = antiDiagonal[col-row+n-1] = True
                backtrack(row+1, string +[ '.'*col + 'Q' + '.'*(n-col-1)])
                columns[col] = diagonal[row+col] = antiDiagonal[col-row+n-1] = False
    
    backtrack(0, [])
    return board, numberofSolutions
    