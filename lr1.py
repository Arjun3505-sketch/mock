# Simple LR(1) Shift-Reduce Parser
# Grammar:
# S -> CC
# C -> cC | d

action = {
    (0, 'c'): ('S', 3),
    (0, 'd'): ('S', 4),

    (1, '$'): ('ACC',),

    (2, 'c'): ('S', 3),
    (2, 'd'): ('S', 4),

    (3, 'c'): ('S', 3),
    (3, 'd'): ('S', 4),

    (4, 'c'): ('R', 3),
    (4, 'd'): ('R', 3),
    (4, '$'): ('R', 3),

    (5, '$'): ('R', 1),

    (6, 'c'): ('R', 2),
    (6, 'd'): ('R', 2),
    (6, '$'): ('R', 2)
}

goto = {
    (0, 'S'): 1,
    (0, 'C'): 2,

    (2, 'C'): 5,

    (3, 'C'): 6
}

prod = {
    1: ('S', "CC"),
    2: ('C', "cC"),
    3: ('C', "d")
}

stack = [0]
inp = input("Enter string (example: cdd$): ")
i = 0

print("\nStack\tInput\tAction")

while True:
    state = stack[-1]
    curr = inp[i]

    print(stack, "\t", inp[i:], "\t", end="")

    if (state, curr) not in action:
        print("REJECTED")
        break

    act = action[(state, curr)]

    if act[0] == 'S':
        print("Shift", curr)
        stack.append(curr)
        stack.append(act[1])
        i += 1

    elif act[0] == 'R':
        pno = act[1]
        left, right = prod[pno]

        print(f"Reduce {left} -> {right}")

        for _ in range(2 * len(right)):
            stack.pop()

        state = stack[-1]
        stack.append(left)
        stack.append(goto[(state, left)])

    elif act[0] == 'ACC':
        print("ACCEPTED")
        break