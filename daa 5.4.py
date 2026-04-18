def solveNQueens(n):
    def is_safe(board, row, col):
        
        for i in range(row):
            if board[i] == col:
                return False
        
       
        for i in range(row):
            if abs(board[i] - col) == abs(i - row):
                return False
        
        return True

    def backtrack(row, board):
        if row == n:
            result.append(["." * c + "Q" + "." * (n - c - 1) for c in board])
            return
        
        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(row + 1, board)
                board[row] = -1

    result = []
    board = [-1] * n
    backtrack(0, board)
    return result


n = 4
solutions = solveNQueens(n)
for sol in solutions:
    for row in sol:
        print(row)
    print()