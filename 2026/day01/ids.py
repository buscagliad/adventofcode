#
#  Day 01 - IDs
#

class day1:
    def __init__(self):
        self.debug = False
        self.ids = {}
        self.list = []
        self.top = [0,0,0]
        self.bottom = [0,0,0]
    def add(self, v):
        if v in self.ids:
            self.ids[v] += 1
        else:
            self.ids[v] = 1
    def part1_info(self):
        if (self.debug) : print(self.ids)
        cpids = self.ids.copy()
        for ix in range(3):
            ixt = 0
            maxn = 0
            for a in cpids:
                if (self.debug) : print(ix, a, top, cpids[a])
                if cpids[a] > maxn :
                    self.top[ix] = a
                    maxn = cpids[a]
                    ixt = a
            if (self.debug) : print("popping ", ixt)
            cpids.pop(ixt)
            if (self.debug) : print(cpids)
        
        print(self.top, self.top[0]*self.top[1]*self.top[2])
        if (self.debug) : print(self.ids)
    def part2_info(self):
        if (self.debug) : print(self.ids)
        cpids = self.ids.copy()
        for ix in range(3):
            ixt = 0
            minn = 10000000000000
            for a in cpids:
                if (self.debug) : print(ix, a, top, cpids[a])
                if cpids[a] < minn :
                    self.bottom[ix] = a
                    minn = cpids[a]
                    ixt = a
            if (self.debug) : print("popping ", ixt)
            cpids.pop(ixt)
            if (self.debug) : print(cpids)
        
        if (self.debug) : print(self.bottom, self.bottom[0]*self.bottom[1]*self.bottom[2])
        if (self.debug) : print(self.ids)

    def max_prod(self):
        return self.top[0]*self.top[1]*self.top[2];
    def min_prod(self):
        return self.bottom[0]*self.bottom[1]*self.bottom[2];
        

ids = day1()

for l in open('data.txt'):
    v = int(l)
    ids.add(v)

ids.part1_info()

print("Part 1 - maximum id product: ", ids.max_prod())

ids.part2_info()

print("Part 2 - minimum id product: ", ids.min_prod())
