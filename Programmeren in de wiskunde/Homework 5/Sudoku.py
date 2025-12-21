def Sudoku(x):
    grid = list(map(int, x[1:-1].split(",")))

    def okidoki(pos, val):
        r = pos // 4
        c = pos % 4

        for i in range(4):
            if grid[r * 4 + i] == val:
                return False
            
        br = (r // 2) * 2
        bc = (c // 2) * 2
        for i in range(br, br + 2):
            for j in range(bc, bc + 2):
                if grid[i * 4 + j] == val:
                    return False
        return True
    def s():
        for i in range(16):
            if grid[i] == 0:
                for val in range(1, 5):
                    if okidoki(i, val):
                        grid[i] = val
                        if s():
                            return True
                        grid[i] = 0
                return False
        return True
    s()
    return grid

print(Sudoku(input()))
