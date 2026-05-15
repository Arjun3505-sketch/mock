# Generate D Record, R Record and Local Symbol Table

code = [
    "PG1 START 0000",
    "EXTDEF A, B",
    "EXTREF C, D",
    "ADD ABC",
    "A SUB PQR",
    "ADD ABC1",
    "B MUL ABC",
    "END"
]

lc = 0
extdef = []
extref = []
symtab = {}

for line in code:
    parts = line.replace(",", "").split()

    if "START" in line:
        lc = int(parts[-1])

    elif parts[0] == "EXTDEF":
        extdef = parts[1:]

    elif parts[0] == "EXTREF":
        extref = parts[1:]

    elif parts[0] == "END":
        break

    else:
        # If line starts with symbol (label)
        if parts[0] not in ["ADD", "SUB", "MUL", "DIV"]:
            symtab[parts[0]] = lc

        lc += 3   # every instruction = 3 bytes

# D Record
print("D Record")
d = "D"
for s in extdef:
    d += "^" + s + "^" + str(symtab[s]).zfill(6)
print(d)

# R Record
print("\nR Record")
r = "R"
for s in extref:
    r += "^" + s
print(r)

# Local Symbol Table
print("\nLocal Symbol Table")
print("Symbol\tValue")
for s in symtab:
    print(s, "\t", str(symtab[s]).zfill(6))