# FIRST Set Program with Epsilon (ε) Handling

grammar = {}

def first_find(symbol):
    # If terminal, return itself
    if not symbol.isupper() and symbol != 'ε':
        return {symbol}

    result = set()

    for rule in grammar[symbol]:
        # If production itself is epsilon
        if rule == 'ε':
            result.add('ε')
            continue

        for ch in rule:
            temp = first_find(ch)

            # Add everything except epsilon
            result.update(temp - {'ε'})

            # If epsilon not present, stop checking further
            if 'ε' not in temp:
                break
        else:
            # If all symbols can produce epsilon
            result.add('ε')

    return result


n = int(input("Enter number of productions: "))

for _ in range(n):
    p = input()          # Example: A=aB|ε
    left, right = p.split("=")
    left = left.strip()
    right = right.strip()

    grammar[left] = [r.strip() for r in right.split("|")]

print("\nFIRST Sets:")

for nt in grammar:
    print(nt, ":", first_find(nt))