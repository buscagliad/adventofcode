#
#  Day 01 - IDs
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

def part2test():
    part2("rybryb")
    part2("rvvvbg")
    part2("groovyyoyo")
    part2("roygbvroygbvroygbv")

#part2test()

with open("data.txt", "r", encoding="utf-8") as file:
    while True:
        first_line = file.readline().rstrip("\r\n")
        if len(first_line) < 2: break
        compath("Part 1", first_line)
        part2(first_line)

