def findexehighestvalue(ss: list, exe: int): # return index of keys 
    ans = []
    mem = []
    while len(ans) < exe:
        c=0
        for i in range(len(ss)):
            if ss[i] > c and i not in ans:
                c = ss[i]
                ind = i
        mem.append(c)        
        ans.append(ind)

    return(ans)


def findexelowestvalue(ss: list, exe: int): # return index of keys 
    ans = []
    while len(ans) < exe:
        for i in range(len(ss)):
            if i == 0 not in ans: # Initialize first value to compare lowest can't decide arbitrary
                c=ss[i]
                ind = i
            if ss[i] < c and i not in ans:
                c = ss[i]
                ind = i    
        ans.append(ind)

    return(ans)

with open("day1.txt", "r") as f:
    lines = f.read().split()
# print(lines)
dd= {}
for i in lines:
    if int(i) in dd.keys():
        dd[int(i)] += 1
    else:
        dd[int(i)] = 0
zz = findexelowestvalue(list(dd.values()), 3)

ans = 1
for i in zz:
    ans*=list(dd.keys())[i]
print(ans) 
