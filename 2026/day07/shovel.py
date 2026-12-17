#
#  Day 07 - shovel
#

import re


# X is at 123,456 means that location X is at coordinates 123,456.
# Y is -2,+8 from X means that location Y's coordinates can be found by starting at location X and then going -2,+8 from there. (So, if X were at 123,456, then Y would be at 121,464.)
# Z is between X and Y means that location Z is exactly halfway between locations X and Y. (So, if X were at 123,456 and Y were at 121,464, then Z would be at 122,460.)
class shovel:
    def __init__(self, fname):
        self.var = dict()
        self.cmd = []   # Z, X, Y (Z is between X and Y)
                        # Y, dx, dy, X (Y is dx,dy from X)
        with open(fname, "r", encoding="utf-8") as file:
            while True:
                inline = file.readline().rstrip("\r\n")
                if len(inline) < 2: break
                words = re.split(r"[ ,]", inline)
                #print(inline, words)
                if words[1] == "is" and words[2] == "at":
                    self.var[words[0]] = [int(words[3]), int(words[4])]
                else:
                    if words[2] == "between":
                        self.cmd.append([True, "between", words[0], words[3], words[5], ""])
                    else:
                        self.cmd.append([True, "delta", words[0], int(words[2]), int(words[3]), words[5]])
    def dump(self):
        print("Variables: ")
        for pt in self.var:
            print(pt, self.var[pt])
        print("Commands: ")
        for cmd in self.cmd:
            print(cmd)
    def process(self):
        nps = 0
        for ix, [tf, typ, var, a, b, c] in enumerate(self.cmd):
            if tf:
                if typ == "between":
                    if a in self.var and b in self.var:
                        self.cmd[ix][0] = False
                        x1, y1 = self.var[a]
                        x2, y2 = self.var[b]
                        self.var[var] = [(x1+x2)//2, (y1+y2)//2]
                        nps += 1
                if typ == "delta":
                    if c in self.var:
                        self.cmd[ix][0] = False
                        dx = a
                        dy = b
                        x, y = self.var[c]
                        self.var[var] = [(x+dx), (y+dy)]
                        nps += 1
        return nps
        
    def inverse(self):
        nps = 0
        for ix, [tf, typ, var, a, b, c] in enumerate(self.cmd):
            if tf:
                if typ == "between":
                    dest = "(UNK)"
                    one = "(UNK)"
                    two = "(UNK)"
                    if a in self.var:
                        one = self.var[a]
                    if b in self.var:
                        two = self.var[b]
                    if var in self.var:
                        dest = self.var[var]
                    print(var, dest, " between ", a, one, " and ", b, two)
                # G is +0,-0 from H
                if typ == "delta":
                    dest = "(UNK)"
                    src = "(UNK)"
                    
                    dx = a
                    dy = b
                    if var in self.var:
                        dest = self.var[var]
                    if c in self.var:
                        src = self.var[c]
                        x, y = src
                    dx = a
                    dy = b
                    print(var, dest, " delta ", dx, dy, " from ", c, src)
        
    def invproc(self):
        nps = 0
        for ix, [tf, typ, var, a, b, c] in enumerate(self.cmd):
            if tf:
                #print("invproc:: ", ix, [tf, typ, var, a, b, c])
                # D is between E and B
                # var          a     b  (c is not used)
                if typ == "between":
                    seta = False
                    setb = False
                    setvar = False
                    vcount = 0
                    if a in self.var:
                        one = self.var[a]
                        setb = True
                        vcount += 1
                    if b in self.var:
                        two = self.var[b]
                        seta = True
                        vcount += 1
                    if var in self.var:
                        dest = self.var[var]
                        setvar = True
                        vcount += 1
                    if vcount < 2:
                        continue
                    if seta and setvar:
                        x, y = self.var[var]
                        x2, y2 = self.var[b]
                        self.var[a] = [2 * x - x2, 2 * y - y2]
                        print(tf, self.cmd[ix])
                        print(a, " set to ", self.var[a], " from ", var, x, y, "and", b, x2, y2)
                    if setb and setvar:
                        x, y = self.var[var]
                        x2, y2 = self.var[a]
                        self.var[b] = [2 * x - x2, 2 * y - y2]
                        print(tf, self.cmd[ix])
                        print(b, " set to ", self.var[b], " from ", var, x, y, "and", a, x2, y2)
                    self.cmd[ix][0] = False
                    nps += 1
                # C is -91,+60 from D
                # var    a   b      c
                if typ == "delta":
                    setc = False
                    setvar = False
                    vcount = 0
                    if c in self.var:
                        one = self.var[c]
                        setc = True
                        vcount += 1
                    if var in self.var:
                        dest = self.var[var]
                        setvar = True
                        vcount += 1

                    if setvar:
                        dx = a
                        dy = b
                        x, y = self.var[var]
                        self.var[c] = [(x-dx), (y-dy)]
                        print(tf, self.cmd[ix])
                        print(c, " set to ", self.var[c], " from ", var, x, y, "and", dx, dy)
                        self.cmd[ix][0] = False
                        nps += 1
        print("invproc: ", nps, "********************")
        return nps

    def val(self, v):
        if v in self.var:
            return self.var[v]
        return -1
    
    def cmds(self):
        return len(self.cmd)
    def cmdstf(self):
        ctrue = 0
        cfalse = 0
        for tf, typ, var, a, b, c in self.cmd:
            if tf: ctrue += 1
            else: cfalse += 1
        return ctrue, cfalse
    def list(self):
        for ix, [tfx, typx, sx, ax, bx, cx] in enumerate(self.cmd):
            if tfx: continue
            for srcname in [sx, ax, bx]:
                #scmd=sorted(self.cmd, key=lambda x: x[2])
                heading = True
                for isx in range(ix+1, len(self.cmd)):
                    tf, typ, var, a, b, c = self.cmd[isx]
                    if tf: continue
                    if typ == "between":
                        t = None
                        if var == srcname:
                            t = "SRC: "
                        if a == srcname:
                            t = "A: "
                        if b == srcname:
                            t = "B: "
                        if t:    
                            if heading:
                                print("************** ", srcname, " *****************")
                                heading = False
                            print(t, srcname, self.cmd[isx])
                    
    def stats(self):
        btw = [0, 0, 0, 0]
        for tf, typ, var, a, b, c in self.cmd:
            if tf: 
                if typ == "between":
                    # var a b
                    n = 0
                    if var in self.var:
                        n += 1
                    if a in self.var:
                        n += 1
                    if b in self.var:
                        n += 1
                    btw[n] += 1
        print("True betweens: ", sum(btw), " 0 defs: ", btw[0], " 1 def: ", btw[1], 
                " 2 def: ", btw[2], " 3 def: ", btw[3])
       

sh = shovel("data.txt")
done = False
cmds = 0
while not done:
    cnt = sh.process()
    cmds += cnt
    if cnt == 0: done = True
#sh.dump()

print("Part 1: SHOVEL location: ", sh.val("SHOVEL"))
print("Commands processed: ", cmds)

#sh.inverse()
done = False
cmds = 0
while not done:
    cnt = sh.invproc()
    cmds += cnt
    if cnt == 0: done = True
sh.dump()

print("Part 2: X location: ", sh.val("X"))
ct, cf = sh.cmdstf()
print("Total commands: ", sh.cmds(), "  True: ", ct, "   False: ", cf)
sh.stats()
sh.list()
