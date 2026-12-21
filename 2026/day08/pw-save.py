
rever = False
printit = True
while desix > 14140000:
    nix -= 1
    if pwd_dist_end < nix:
        pwd_dist_end = nix - pwd_dist_end
        rever =  not rever
        printit = True
    else:
        pwd_dist_end -= nix
    desix -= pwd_dist_end
    if printit:
        print("step: ", nix, "  pos: ", desix, "  end: ", pwd_dist_end, " reverse: ", rever)
    printit = False

#
# PWD will be 
#

sindex = fpos + Password_start - 1
#
# which step will we use from the 'created' password
# to syphon of the correct password?
# Lets do start + 5 (to be safe?)
# 
newstep = Password_start + 5
newindex = sindex - trinum(nix-1) + trinum(newstep)

anotherpwd = pwd[newindex:newindex+Password_length]
#locate(pwd, anotherpwd, 400)
#anotherpwd = "edebcaac"
#locate(pwd, p1test, 10) #p2test, 20)
print("desired index: ", "newindex: ", newindex, "  T(nix-1):", trinum(nix-1), 
    " newstep: ", newstep, "  T(newstep): ", trinum(newstep), "  password: ", anotherpwd)
success, index, delta = repeat(pwd, anotherpwd)

def pwdall(p, i, s1, s2):
    while(s1 < s2):
        print("Step: ", s1, "  index: ", i, "   pwd: ", pwd[i:i+Password_length])
        s1 += 1
        i += s1 + 1

#pwdall(pwd, index+Password_start, delta, 1360)
#
# the index relative to the nix position (the one just
# before INDEX = 10^14 + Password_start
#
# We need to search for INDEX = nix
#
# print(fpos+Password_start, ix.pos(nix-1), fpos+Password_start - ix.pos(nix-1))

# fail: newindex:  1751164 jhsfdmcjtshmcjtf
# fail: newindex:  2663089 dmhdmcjhsfdmcjtf
# fail: Step:  1359   index:  923766    pwd:  jmhtfshmcjtfdmht

for n in range(1350, 1360):
    i = stepStartIndex(n) + Password_start
    if pwd[i:i+8] != anotherpwd:
        print("Step: ", n, "Index: ", i, "  Password: ", pwd[i:i+Password_length])

def locaterev(p, k):
	lasti = 0
	revk = k[::-1]
	for i in range(len(p)-len(k), 0, -1):
		ss = p[i:i+len(k)]
		if ss == k:
			print(lasti - i, i, k, p[i:i+len(k)])
			lasti = i
		if ss == revk:
			print(lasti - i, i, k, p[i:i+len(k)])
			lasti = i

class pwdpos():
    def __init__(self, I, delta):
        self.start_index = I
        self.step = delta
        self.constant = I - delta * (delta + 1)//2
        print("pwdpos class constructor  I: ", self.start_index, " delta: ", self.step, "  const: ", self.constant)
    def start(self):
        return self.start_index
    def pos(self, n):
        #print(n)
        v = self.constant + n * (n + 1)//2
        #print(n, v)
        return v

#
# locate will print from index s, 
# m instances of the string k
# the index and the delta from the last is
# printed
#
def locate(s, k, m):
    last = 0
    di = 0
    step = 0
    i = 0
    print("locate:  len(s): ", len(s), "  k", k, "  m", m)
    revk = ""
    for i in range(len(k)-1, -1, -1): revk += k[i]
    for i in range(len(s)):
        a = s[i:i+len(k)]
        if a == k or a == revk:
            step = getStep(i)
            #
            # compute delta index - which is the offset of index i from length at step s
            #
            di = plen(step)-i
            print(m, "locate:: key=", a, "  index: ", i, "  stepA: ", i - last, "  getStep: ", step, "  di: ", di)
            last = i
            m -= 1
        if di <= 0 and step > 200: 
            print(m, "XX locate:: key=", a, "  index: ", i, "  stepA: ", i - last, "  getStep: ", step, "  di: ", di)
            return
    print(i, len(s))
#Part 1:  jcmdfshfthmdftjc
#
# find occurances of rs in s
# looking at the indeces of those occurence
# will look for 5 second divided differences 
# equal to 1 in a row.  What is return is an
# index and the first divided difference
#
def repeat(s, rs):
    st = 0
    ln = len(rs)
    sr = st + ln
    l0 = 0
    l1 = 0
    l2 = 0
    sddcount = 0
    last = 0
    inarow = 5
    for i in range(len(s)-len(rs)):
        a = s[i:i+ln]
        if a == rs:
            l2 = l1
            l1 = l0
            l0 = i
            sdd = l2 - 2 * l1 + l0
            #print(rs, i, i - last)
            if sdd == 1: sddcount += 1
            else: sddcount = 0
            if sddcount == inarow:
                subt = i-last
                for _ in range(inarow):
                    l0 -= subt
                    subt -= 1
                return True, l0, subt
            last = i
    return False, 0, 0
