
def solve_n_queens(n):
    if n < 1:
        return []

    result = []
    board = []

    def backtrack(row):
        if row == n:
            result.append(board.copy())
            return

        for col in range(n):
            valid = True

            for r in range(row):
                if board[r] == col or abs(board[r] - col) == abs(r - row):
                    valid = False
                    break

            if valid:
                board.append(col)
                backtrack(row + 1)
                board.pop()

    backtrack(0)
    return result
