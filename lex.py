keywords=["if","else","switch","def","init"]

tokens = input("Enter list").split()

for t in tokens:
    if t in keywords:
        print(f"<KEYWORD>:{t}")
    elif t.isidentifier():
        print(f"<IDENTIFIER>: {t}")
    elif t.isdigit():
        print(f"<DIGIT: {t}")
    elif t in ["+",'-','*','/']:
        print(f"<operator>: {t}")
    else:
        print(f"<unkown>: {t}")

