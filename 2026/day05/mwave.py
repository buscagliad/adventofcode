#
#  Day 04 - Bar Codes
#

def digs(d, v):
    d.clear()
    while v > 0:
        d.insert(0, v % 10)
        #print("digs ", d, v)
        v //= 10

def value(d):
    v = 0
    for i in range(len(d)):
        v = 10 * v + int(d[i])
    return v

def add(d, a):
    if len(d) == 4: return
    d.append(a)
    
def mult(d, a):
    v = value(d) * a
    if v > 9999: return
    d.clear()
    digs(d, v)

def bkspace(d):
    if len(d) == 0: return
    d.pop()

def div(d, a):
    #print("div ", d, a, value(d))
    v = value(d) // a
    digs(d, v)
    #print("div ", d, v, a)

def rep(d, a, b):
    for i in range(len(d)):
        if d[i] == a: d[i] = b

def octal(d):
    v = value(d)
    if v >= 4096: return  # 4096 = 10000 octal
    o = oct(v)
    d.clear()
    for i in range(2, len(o)):
        d.append(int(o[i]))

NUM_BUTTONS_TEST = 6
def eval_run_test(d, n):  # [9] [*9] [/2] [1->9] [oct] [bksp]
    match n:
        case 0: 
            add(d, 9)
        case 1:
            mult(d, 9)
        case 2:
            div(d, 2)
        case 3:
            rep(d, 1, 9)
        case 4:
            octal(d)
        case 5:
            bkspace(d)

NUM_BUTTONS_PART1 = 9
def eval_run_part1(d, n):  # [0->7] [*7] [1->9] [*6] [1] [6] [/3] [bksp] [oct]
    match n:
        case 0: 
            rep(d, 0, 7)
        case 1:
            mult(d, 7)
        case 2:
            rep(d, 1, 9)
        case 3:
            mult(d, 6)
        case 4:
            add(d, 1)
        case 5:
            add(d, 6)
        case 6:
            div(d, 3)
        case 7:
            bkspace(d)
        case 8:
            octal(d)


def eval_3(a, b, c):
    d = [0]
    eval_run(d, a)
    #print(d)
    eval_run(d, b)
    #print(d)
    eval_run(d, c)
    #print("test 3:  a: ", a, " b: ", b, " c: ", c, "   -> ", d, value(d))
    return value(d)
    
def eval_2(a, b):
    d = [0]
    eval_run(d, a)
    eval_run(d, b)
    #print("test 2:  a: ", a, " b: ", b, "   -> ", d, value(d))    
    return value(d)
    
def eval_1(a):
    d = [0]
    eval_run(d, a)
    #print("test 1:  a: ", a,  d, value(d))
    return value(d)
    
def eval_n(n):
    d = [0]
    while n > 0:
        eval_run(d, n%10)
        n //= 10
    return value(d)


def part1_testx():
    nums = set()
    for n in range(10000000):
        nums.add(eval_n(n))
    for a in range(10000):
        if not a in nums:
            print("First missing: ", a)
    print("Part 1 test: ", sorted(nums), sum(nums))
    

def part1_test():
    nums = set()
    for n in range(NUM_BUTTONS):
        nums.add(eval_1(n))
        
    for n in range(NUM_BUTTONS):
        for m in range(NUM_BUTTONS):
            nums.add(eval_2(n,m))

    for n in range(NUM_BUTTONS):
        for m in range(NUM_BUTTONS):
            for l in range(NUM_BUTTONS):
                nums.add(eval_3(n,m,l))
            
    print("Part 1 test: ", sum(nums)) # sorted(nums), sum(nums))
            


#eval_3(0, 4, 4)

NUM_BUTTONS = NUM_BUTTONS_PART1
eval_run = eval_run_part1


part1_test()  # 14373

def part2_test():
    nums = set()
    nums.add(0)
    done = False
    while not done:
        done = True
        addlist = set()
        for m in nums:
            for n in range(NUM_BUTTONS):
                d = []
                digs(d, m)
                eval_run(d, n)
                v = value(d)
                if not v in nums:
                    addlist.add(v)
                    done = False
        for a in addlist:
            nums.add(a)
    
    print("Part 2 test: ", sum(nums)) # sorted(nums), sum(nums))

part2_test()
