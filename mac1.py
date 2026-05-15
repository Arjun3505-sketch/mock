code = [
    "MACRO",
    "INCR &ARG1,&ARG2",
    "LDA &ARG1",
    "ADD &ARG2",
    "STA &ARG1",
    "MEND",
    "START",
    "INCR A,B",
    "END"
]


deftab=[]
nametab=[]

inside_macro= False
start=0

for line in code:
    if line=="MACRO":
        inside_macro=True
        start=len(deftab)+1
        continue

    if inside_macro:
        deftab.append(line)
    
    if len(deftab)==start:
        name=line.split()[0]

    if line=="MEND":
        end=len(deftab)
        nametab.append([name,start,end])
        inside_macro=False


print("DEFTAB")
print(deftab)
for i,line in enumerate(deftab,1):
    print(i,line)


print("NAME TAB")
print("NAME\tSTART\tEND")
print(nametab)
for n in nametab:
    print(n[0],"\t",n[1],"\t",n[2])
