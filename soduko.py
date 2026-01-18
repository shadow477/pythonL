from dokusan import generators
import numpy as np

# Generate a random Sudoku puzzle and convert it to a 9x9 grid
burger = np.array(list(str(generators.random_sudoku(avg_rank=1000))))
grid = burger.astype(int).reshape(9, 9)
print('ORIGINAl GRID: ')
print(grid)

def check(grid, r, c, k):
    notIn_row = k not in grid[r]
    notIn_column = k not in [grid[i][c] for i in range(9)]
    notIn_box = k not in [grid[i][j] for i in range(r // 3 * 3, r // 3 * 3 + 3) for j in range(c // 3 * 3, c // 3 * 3 + 3)]
    return notIn_row and notIn_column and notIn_box

def solve(grid, r=0, c=0):
    if r == 9:
        return True
    elif c == 9:
        return solve(grid, r + 1, 0)
    elif grid[r][c] != 0:
        return solve(grid, r, c + 1)
    else:
        for k in range(1, 10):
            if check(grid, r, c, k):
                grid[r][c] = k
                if solve(grid, r, c + 1):
                    return True
                grid[r][c] = 0
        return False

if solve(grid):
    print("Solved Sudoku grid:")
    print(grid)
else:
    print("No solution found.")