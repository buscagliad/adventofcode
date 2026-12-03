#
#  Day 03 - Squares
#

def printmat(mat, fsz):
    print("Forest is ", fsz, " x ", fsz)
    for i in range(fsz):
        for j in range(fsz):
            print(mat[i][j], end="")
        print()

def countsqr(mat, matsz):
    sqrsz = 1
    numsqrs = 0
    numallsqrs = 0
    for sqrsz in range(1, matsz):
        for x in range(matsz-sqrsz):
            xl = x
            xr = xl+sqrsz
            for y in range(matsz-sqrsz):
                yu = y
                yl = yu+sqrsz
                corners = mat[xl][yu]+mat[xr][yu]+mat[xr][yl]+mat[xl][yl]
                if corners ==  4: 
                    numsqrs += 1
                    numallsqrs += 1
                for dx in range(1, sqrsz):
                    corners = mat[xl+dx][yu]+mat[xr][yu+dx]+mat[xr-dx][yl]+mat[xl][yl-dx]
                    if corners ==  4: 
                        numallsqrs += 1

    print("Part 1: Number of squares: ", numsqrs)
    print("Part 2: Number of ALL squares: ", numallsqrs)
    
    
MCOLS = 300
NROWS = 300

forest = [[0 for _ in range(MCOLS)] for _ in range(NROWS)]

row = 0
with open("data.txt", "r", encoding="utf-8") as file:
    while True:
        first_line = file.readline().rstrip("\r\n")
        if len(first_line) < 2: break
        for i, a in enumerate(first_line):
            if a == "#": forest[row][i] = 1
        row += 1

#printmat(forest, row)
countsqr(forest, row)
