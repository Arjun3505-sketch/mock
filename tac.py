# Uncomment the required section in exam
# 1. Prefix to Quadruples & Triples
# 2. Infix to Postfix Conversion
# 3. Prefix to Postfix Conversion


# =========================================
# PREFIX TO QUADRUPLES AND TRIPLES
# =========================================

exp = input("Enter Prefix Expression : ")

print("\nQuadruples")
print("op\targ1\targ2\tresult")

stack = []
temp = 1

for ch in reversed(exp):

    if ch not in ['+', '-', '*', '/']:
        stack.append(ch)

    else:
        a = stack.pop()
        b = stack.pop()

        result = 't' + str(temp)
        temp += 1

        print(f"{ch}\t{a}\t{b}\t{result}")

        stack.append(result)


print("\nTriples")
print("index\top\targ1\targ2")

stack1 = []
index = 0

for ch in reversed(exp):

    if ch not in ['+', '-', '*', '/']:
        stack1.append(ch)

    else:
        a = stack1.pop()
        b = stack1.pop()

        print(f"{index}\t{ch}\t{a}\t{b}")

        stack1.append(f"({index})")
        index += 1



# =========================================
# INFIX TO POSTFIX CONVERSION
# =========================================

"""
exp = input("Enter Infix Expression : ")

priority = {
    '+':1,
    '-':1,
    '*':2,
    '/':2,
    '^':3
}

stack = []
postfix = ""

for ch in exp:

    if ch.isalnum():
        postfix += ch

    elif ch == '(':
        stack.append(ch)

    elif ch == ')':

        while stack and stack[-1] != '(':
            postfix += stack.pop()

        stack.pop()

    else:

        while (stack and stack[-1] != '(' and
               priority[ch] <= priority[stack[-1]]):

            postfix += stack.pop()

        stack.append(ch)

while stack:
    postfix += stack.pop()

print("Postfix Expression :", postfix)
"""



# =========================================
# PREFIX TO POSTFIX CONVERSION
# =========================================

"""
exp = input("Enter Prefix Expression : ")

stack = []

for ch in reversed(exp):

    if ch.isalnum():
        stack.append(ch)

    else:
        a = stack.pop()
        b = stack.pop()

        temp = a + b + ch

        stack.append(temp)

print("Postfix Expression :", stack[0])
"""