
Seed = "jshtfdmc"
Password_start = 1345
Password_length = 16

Seed = "abcde"
Password_start = 60
Password_length = 8
p1test="dceacbed"
#Part 1 Test Answer = "dceacbed"
p2test="edebcaac"
#Part 2 Test Answer = "edebcaac"


def trinum(n):
    return n * (n + 1) // 2
    
def stepStartIndex(s):
    if (s <= 0) : return 0
    return Password_length + s * (s + 1) // 2 - 1
    
def plen(n):
    return len(Seed) + n * (n + 1) // 2

def strrev(s, n):
    rs = ""
    for i in range(2*n-2, n-2, -1):
        #print(n, i)
        rs += s[i]
    return rs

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

#
# given an index - what step are we in the pwd?
#
def getStep(i):
    v = len(Seed) + 1
    s = 1
    if i <= v: return s
    ## at step 1 created password length is the Seed length + 1
    done = False
    while not done:
        s += 1
        v += s
        if v >= i: done = True
    
    return s

# for k in range(100):
    # print(k, getStep(k))
# exit(1)
                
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
    for i in range(len(s)):
        a = s[i:i+len(k)]
        if a == k:
            step = getStep(i)
            #
            # compute delta index - which is the offset of index i from length at step s
            #
            di = plen(step)-i
            print(m, "locate:: key=", k, "  index: ", i, "  stepA: ", i - last, "  getStep: ", step, "  di: ", di)
            last = i
            m -= 1
        if di <= 0 and step > 200: 
            print(m, "XX locate:: key=", k, "  index: ", i, "  stepA: ", i - last, "  getStep: ", step, "  di: ", di)
            return
    print(i, len(s))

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



#100000000000000 = 10^14
#
# need to build a sequence of the password long enough to 
# cover the numbers in question
#
def createpwd(s, steps, debug=False):
    pwd = s
    for step in range(1, steps+1):
        pwd = pwd + strrev(pwd, step)
        if (debug): print(step, pwd, len(pwd), plen(step))
    return pwd

pwd = Seed
pwd = createpwd(Seed, 10000)
#exit(10)

# step = 4700
# index = trinum(step)+7
# for n in range(1,10):
    # print(n, pwd[index:index+Password_length])
    # step -= 1
    # index -= step
    

part1pwd = pwd[Password_start-1:Password_start+Password_length-1]
print("Part 1: ", part1pwd)

def keylist(s, a):
    #print("keylist", a, len(s))
    last = 0
    for i in range(len(s)):
        c = s[i:len(a)]
        if c == a:
            print(i+1, c, i - last)
            last = i

# print("Length of created password is: ", len(pwd))
# keylist(pwd, Seed)
# exit(1)
#
# find repeated passwords (must repeat as defined in repeat)
#
success, index, delta = repeat(pwd, part1pwd)
ix = pwdpos(index, delta)

fpos = 100000000000000
desix = fpos + Password_start
nix  =  14142134
while ix.pos(nix) < fpos:
    nix += 1
print("Step when (desired)", desix, " index would occur: ", nix-1)
print("nix: ", nix, " position at nix-1 step: ", ix.pos(nix-1))
print("               position at nix step: ", ix.pos(nix))
pwd_dist_end = ix.pos(nix) - desix - Password_length
print("   end of desired password distance to end of step pwd length: ", pwd_dist_end)
print("               delta from start: ", desix - ix.pos(nix-1))
print("               delta from end: ", ix.pos(nix)-desix)
exit(1)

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
