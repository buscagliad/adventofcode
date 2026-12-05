#
#  Day 04 - Bar Codes
#

def shrink(c):
    for i in range(len(c)-1, 0, -1):
        a = c[i]
        if a == '?': continue

def isok(st, n):
    c = list(st)
    for i in range(len(c)-1, n-1, -1):
        a = c[i]
        if a == '?': continue
        if c[i - n] == c[i] or c[i - n] == '?': 
            c[i] = '?'
            c[i - n] = a
            #print(n, c)
        else:
            return False
    return True
    

def mincnt(c):
    #print(c)
    fl = ""
    mv = 1
    for i, a in enumerate(c):
        if a != '?':
            if not a in fl: 
                fl += a
            #print(i, a)
    if len(fl) <= 1: 
        #print(c)
        return 1
    else:
        if len(fl) > 1:
            for t in range(2, len(c)+1):
                if isok(c, t): 
                    mv = t
                    break
    return mv

count = 0
maxlen = 0
longcode = ""
with open("data.txt", "r", encoding="utf-8") as file:
    while True:
        first_line = file.readline().rstrip("\r\n")
        if len(first_line) > maxlen: maxlen = len(first_line)
        if len(first_line) < 2: break
        s = mincnt(first_line)
        longcode += first_line
        count += s
        # print(first_line, s, count)



print("Part 1: ", count)  # 7787 is too low
print("Part 2: ", mincnt(longcode))
