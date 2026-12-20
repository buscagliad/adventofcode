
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

