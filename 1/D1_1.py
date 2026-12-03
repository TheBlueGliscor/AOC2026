def findexehighestvalue(ss: list, exe: int): # return index of keys 
    ans = []
    while len(ans) < exe:
        c=0
        for i in range(len(ss)):
            if ss[i] > c and i not in ans:
                c = ss[i]
                ind = i   
        ans.append(ind)

    return(ans)
    

with open("day1.txt", "r") as f:
    lines = f.read().split()
dd= {}
for i in lines:
    if int(i) in dd.keys():
        dd[int(i)] += 1
    else:
        dd[int(i)] = 0

zz = findexehighestvalue(list(dd.values()), 3)

ans = 1
for i in zz:
    ans*=list(dd.keys())[i]
    print(list(dd.keys())[i])
    
print(ans) 
