import math

Seed = "jshtfdmc"
Password_start = 1345
Password_length = 16
p2test="htfshjcfdfshjcmd"

# Seed = "abcde"
# Password_start = 60
# Password_length = 8
# p1test="dceacbed"
# #Part 1 Test Answer = "dceacbed"
# p2test="edebcaac"
# p2testrev="caacbede"
# #Part 2 Test Answer = "edebcaac"

# compute the nth triange number
def trinum(n):
    return n * (n + 1) // 2

# length of password at step n
def plen(n):
    return len(Seed) + n * (n + 1) // 2

# return the reverse string from step n
# at step n, the we want to reverse the
# string starting at n-1 (would be at n
# if we starting indexing at 0 - i.e.
# index n-1 is the nth character)
# and going for n characters, so we are
# wanting the reverse of s[n-1..2n-2] -
# which is exactly n characters.
#
def strrev(s, n):
	return s[n-1:2*n-1][::-1]
    # rs = ""
    # for i in range(2*n-2, n-2, -1):
        # #print(n, i)
        # rs += s[i]
    # return rs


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

def howmanysteps(p):
	n = len(p)
	j = (int( math.sqrt(8*n+1) ) - 1 ) // 2
	return j
    
#
# getearly will find an earlier version of the string
# p[ix:ix+n] in the password string: p
#
# 1. find what step ix is determined on (ixStep)
# 2. determine the length of the string from ix to end of that step
# 3. because that part of the string was formed from the reverse of
#    the string starting at step ixStep, and it runs ixStep characters
# 4. the reverse of the string at p[ix:is+n] will be found at:
#       p[ixStep:ixStep-n:-1]
def getearly(p, ix, n, answer):
# 1. find what step ix is determined on (ixStep)
    ixStep = getStep(ix)
# 2. determine the length of the string from ix to end of that step
    slen = plen(ixStep)  # length of string
    dix = slen - ix
# 3. because that part of the string was formed from the reverse of
#    the string starting at step ixStep, and it runs ixStep characters
    nix = ixStep + dix - 1
    
# 4. the reverse of the string at p[ix:is+n] will be found at:
#       p[ixStep:ixStep-n:-1]
    rs = p[nix:nix-n:-1]
    if 0:
        print("String: ", answer, " ix:", ix, "nix:", nix, "  ixstep: ", ixStep, "  matching string is: ", rs)
        if rs == answer:
            print("SUCCESS!!")
        else:
            print("FAILURE")
    return rs

def validatepwd(p):
	val = True
	for s in range(1, howmanysteps(p)):
		t = trinum(s)+len(Seed)-s
		pfor = p[s-1:2*s-1]
		prev = p[t:t+s][::-1]
		if  pfor != prev:
			print("Step ", s, " Left: ", pfor, "  Added: ", p[t:t+s], "  rev: ", prev)
			val = False
	return val

pwd = Seed
pwd = createpwd(Seed, 10000)
print(pwd[0:50])
validatepwd(pwd)

print("Created password string: length = ", len(pwd), "  Valid: ", validatepwd(pwd))


part1pwd = pwd[Password_start-1:Password_start+Password_length-1]
print("Part 1: ", part1pwd)


#
# desix will be the index of the start of the secret password
#
fpos = 100000000000000
desix = fpos + Password_start

# nix is the step that desix occured

nix = getStep(desix)


p2ans = getearly(pwd, desix, Password_length, p2test)
print("Part 2 answer: ", p2ans, "  TRUTH: ", p2test)
