# N-Queens Problem (Backtracking Algorithm)
# Overall Time Complexity: O(n!) - Explores possible queen placements with pruning
# Overall Space Complexity: O(n²) - Board storage + recursion stack


def nQueens(n):
    """
    Solves the N-Queens problem using backtracking with constraint sets
    Time Complexity: O(n!) - Backtracking explores permutations with pruning
    Space Complexity: O(n²) - Board (n×n) + sets (O(n)) + recursion stack (O(n))
    """
    posDia = set()  # Tracks positive diagonals (r - c)
    negDia = set()  # Tracks negative diagonals (r + c)
    cols = set()  # Tracks occupied columns

    board = [["." for _ in range(n)] for _ in range(n)]
    res = []

    # Place first queen as per user input
    fr = int(input("Give the row no. of the First Queen:"))
    fc = int(input("Give the col no. of the First Queen:"))

    board[fr][fc] = "Q"
    cols.add(fc)
    negDia.add(fr + fc)
    posDia.add(fr - fc)

    def backtrack(r):
        """
        Recursive backtracking function
        Time: O(n!) with pruning, visits valid positions only
        Space: O(n) recursion depth
        """
        if r == n:
            copy = ["".join(row) for row in board]
            res.append(copy)
        for c in range(n):
            # Check if position is safe (O(1) set lookups)
            if (r + c) in negDia or (r - c) in posDia or c in cols:
                continue

            # Place queen
            negDia.add(r + c)
            posDia.add(r - c)
            cols.add(c)
            board[r][c] = "Q"

            backtrack(r + 1)

            # Backtrack - remove queen
            negDia.remove(r + c)
            posDia.remove(r - c)
            cols.remove(c)
            board[r][c] = "."

    backtrack(fr + 1)
    return res


print(nQueens(4))
