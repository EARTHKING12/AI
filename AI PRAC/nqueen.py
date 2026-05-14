# N-Queens Problem
# Branch and Bound + Backtracking
# Step-by-Step Execution

# Function to print chess board
def print_board(board, n):

    print()

    for i in range(n):

        print("+---" * n + "+")

        for j in range(n):

            if board[i][j] == 1:
                print("| Q ", end="")
            else:
                print("|   ", end="")

        print("|")

    print("+---" * n + "+")


# Function to solve N Queen
def solve_nqueen(board,
                 row,
                 n,
                 columns,
                 leftDiagonal,
                 rightDiagonal):

    # Base Condition
    if row == n:

        print("\nFINAL SOLUTION FOUND")

        print_board(board, n)

        return True

    print(f"\n========== ROW {row} ==========")

    # Try every column
    for col in range(n):

        print(f"\nChecking Position ({row},{col})")

        # Check safe position
        if (columns[col] == False and
            leftDiagonal[row - col + n - 1] == False and
            rightDiagonal[row + col] == False):

            print(f"SAFE -> Place Queen at ({row},{col})")

            # Place Queen
            board[row][col] = 1

            # Mark arrays
            columns[col] = True
            leftDiagonal[row - col + n - 1] = True
            rightDiagonal[row + col] = True

            print("\nBoard After Placing Queen")

            print_board(board, n)

            # Recursive call
            if solve_nqueen(board,
                             row + 1,
                             n,
                             columns,
                             leftDiagonal,
                             rightDiagonal):

                return True

            # Backtracking
            print(f"\nNO SAFE POSITION IN NEXT ROW")

            print(f"BACKTRACKING FROM ({row},{col})")

            # Remove Queen
            board[row][col] = 0

            # Unmark arrays
            columns[col] = False
            leftDiagonal[row - col + n - 1] = False
            rightDiagonal[row + col] = False

            print("\nBoard After Backtracking")

            print_board(board, n)

        else:

            print(f"NOT SAFE at ({row},{col})")

    return False


# ---------------- MAIN PROGRAM ----------------

n = int(input("Enter value of N: "))

# Empty Board
board = [[0 for i in range(n)] for j in range(n)]

# Arrays for Branch and Bound
columns = [False] * n
leftDiagonal = [False] * (2 * n)
rightDiagonal = [False] * (2 * n)

print("\nINITIAL EMPTY BOARD")

print_board(board, n)

# Solve N Queen Problem
result = solve_nqueen(board,
                      0,
                      n,
                      columns,
                      leftDiagonal,
                      rightDiagonal)

if result == False:

    print("No Solution Exists")


#output:
'''
PS C:\Users\Bhoskar Bhakti\OneDrive\Desktop\AI PRAC> python .\nqueen.py
Enter value of N: 4

INITIAL EMPTY BOARD

+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 0 ==========

Checking Position (0,0)
SAFE -> Place Queen at (0,0)

Board After Placing Queen

+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 1 ==========

Checking Position (1,0)
NOT SAFE at (1,0)

Checking Position (1,1)
NOT SAFE at (1,1)

Checking Position (1,2)
SAFE -> Place Queen at (1,2)

Board After Placing Queen

+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   | Q |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 2 ==========

Checking Position (2,0)
NOT SAFE at (2,0)

Checking Position (2,1)
NOT SAFE at (2,1)

Checking Position (2,2)
NOT SAFE at (2,2)

Checking Position (2,3)
NOT SAFE at (2,3)

NO SAFE POSITION IN NEXT ROW
BACKTRACKING FROM (1,2)

Board After Backtracking

+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

Checking Position (1,3)
SAFE -> Place Queen at (1,3)

Board After Placing Queen

+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   |   | Q |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 2 ==========

Checking Position (2,0)
NOT SAFE at (2,0)

Checking Position (2,1)
SAFE -> Place Queen at (2,1)

Board After Placing Queen

+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   |   | Q |
+---+---+---+---+
|   | Q |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 3 ==========

Checking Position (3,0)
NOT SAFE at (3,0)

Checking Position (3,1)
NOT SAFE at (3,1)

Checking Position (3,2)
NOT SAFE at (3,2)

Checking Position (3,3)
NOT SAFE at (3,3)

NO SAFE POSITION IN NEXT ROW
BACKTRACKING FROM (2,1)

Board After Backtracking

+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   |   | Q |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

Checking Position (2,2)
NOT SAFE at (2,2)

Checking Position (2,3)
NOT SAFE at (2,3)

NO SAFE POSITION IN NEXT ROW
BACKTRACKING FROM (1,3)

Board After Backtracking

+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

NO SAFE POSITION IN NEXT ROW
BACKTRACKING FROM (0,0)

Board After Backtracking

+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

Checking Position (0,1)
SAFE -> Place Queen at (0,1)

Board After Placing Queen

+---+---+---+---+
|   | Q |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 1 ==========

Checking Position (1,0)
NOT SAFE at (1,0)

Checking Position (1,1)
NOT SAFE at (1,1)

Checking Position (1,2)
NOT SAFE at (1,2)

Checking Position (1,3)
SAFE -> Place Queen at (1,3)

Board After Placing Queen

+---+---+---+---+
|   | Q |   |   |
+---+---+---+---+
|   |   |   | Q |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 2 ==========

Checking Position (2,0)
SAFE -> Place Queen at (2,0)

Board After Placing Queen

+---+---+---+---+
|   | Q |   |   |
+---+---+---+---+
|   |   |   | Q |
+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   |   |   |
+---+---+---+---+

========== ROW 3 ==========

Checking Position (3,0)
NOT SAFE at (3,0)

Checking Position (3,1)
NOT SAFE at (3,1)

Checking Position (3,2)
SAFE -> Place Queen at (3,2)

Board After Placing Queen

+---+---+---+---+
|   | Q |   |   |
+---+---+---+---+
|   |   |   | Q |
+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   | Q |   |
+---+---+---+---+

FINAL SOLUTION FOUND

+---+---+---+---+
|   | Q |   |   |
+---+---+---+---+
|   |   |   | Q |
+---+---+---+---+
| Q |   |   |   |
+---+---+---+---+
|   |   | Q |   |
+---+---+---+---+
PS C:\Users\Bhoskar Bhakti\OneDrive\Desktop\AI PRAC> 
'''