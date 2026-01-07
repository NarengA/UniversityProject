sudoku ={}
for j in range(3):
    l_all = []
    for ـ in range(3):
        m = list(map(int,input().split()))
        l_all.append(m)
    sudoku[j] = l_all

for block in sudoku:
    g = sudoku[block]
    for r in range(3):
        for c in range(3):
            if g[r][c] == 0:
                for n in range(1, 10):
                    row_vals = g[r]
                    col_vals = [g[i][c] for i in range(3)]
                    block_vals = [g[i][j] for i in range(3) for j in range(3)]

                    if n not in row_vals and n not in col_vals and n not in block_vals:
                        g[r][c] = n
                        break