code = [
    "i = 0",
    "sum = 0",
    "if i >= 10 goto 7",
    "sum = sum + i",
    "i = i + 1",
    "goto 3",
    "print sum"
]

leader=[1]

for i,line in enumerate(code,1):
    if "goto" in line:
        target=int(line.split()[-1])
        if target not in leader:
            leader.append(target)
        if i+1<=len(code) and i+1 not in leader:
            leader.append(i+1)

leader.sort()
print("Leaders: ", leader)

for i in range(len(leader)):
    start=leader[i]

    if i+1 < len(leader):
        end = leader[i+1]-1
    else:
        end=len(code)

    print('B',i+1)

    for j in range(start,end+1):
        print(j, ":", code[j-1])
