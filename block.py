blocks={}
current="" 
n = int(input("Enter numbr of  lines"))
for _ in range(n):
    line =input()
    if line.startswith("USE"):
        current=line.split()[-1]
        blocks[current]=0
    elif "RESW" in line:
        blocks[current]+= int((line.split()[-1]))*3
    elif "RESB" in line:
        blocks[current]+= int(line.split()[-1])
    elif "WORD" in line:
        blocks[current]+=3
    else:
        blocks[current]+=3

print(blocks)

addr=1000
for b in blocks:
    print(b, "Start:", addr, "Length:", blocks[b])
    addr += blocks[b]