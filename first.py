grammar={}

def first_find(symbol):
    if not symbol.isupper():
        return {symbol}
    
    result =set()

    for rule in grammar[symbol]:
        first_char=rule[0]

        if not first_char.isupper():
            result.add(first_char)  
        else:
            result.update(first_find(first_char))
    return result

n = int(input("Enter number of productions "))

for _ in range(n):
    p =input()
    left , right =p.split("=")
    grammar[left]=right.split("|")

print("\nFirst sets")

for nt in grammar:
    print(nt ,": ",first_find(nt) )