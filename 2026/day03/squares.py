#
#  Day 03 - Squares
#

class roygbv:
    def __init__(self):
        self.debug = False
        self.path = "roygbv"
        self.current = 'r'

        self.pval = {}
        self.pval['r'] = 0
        self.pval['o'] = 1
        self.pval['y'] = 2
        self.pval['g'] = 3
        self.pval['b'] = 4
        self.pval['v'] = 5
        self.lastv = 0
        self.lastc = 'r'
    def valid(self, n):
        return n in "roygbv"
    def next(self, n):
        cur = self.pval[n]
        sqrs = cur - self.lastv
        if sqrs <= 0: sqrs += 6
        self.lastv = cur

        if self.debug: print("From ", self.lastc, " To ", n, " == ", sqrs)
        self.lastc = n
        return sqrs

def compath(text, pgm):
    path = roygbv()
    num = 0
    for a in pgm:
        v = path.next(a)
        num += v
        #print(a, v, num)
    print(text, " : ", num)

def maxsort (instr):
    """ Function doc """
    outstr = ""
    while len(outstr) < len(instr):
        for ltr in "rvbgyo":
            for a in instr:
                if a == ltr:
                    outstr += a
    return outstr
        
def part2(instr):
    ntest = maxsort(instr)
    compath("Part 2", ntest)
    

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
