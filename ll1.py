table={
    ('E','('):"TY",
    ('E','i'):"TY",
    ('Y','+'):"+TY",
    ('Y',')'):"e",
    ('Y','$'):"e",
    ('T','('):"FX",
    ('T','i'):"FX",
    ('X','+'):"e",
    ('X','*'):"*FX",
    ('X',')'):"e",
    ('X','$'):"e",
    ('F','('):"(E)",
    ('F','i'):"i",
}

stack= ['$','E']
intp = input("Enter input")
i = 0

while stack:
    top =stack[-1]
    curr=intp[i]

    print(" ".join(stack), "\t", intp[i:], '\t', end="")

    if curr==top:
        stack.pop()
        i+=1
        print("Match",curr )
    
    elif top.isupper():
        if(top,curr) not in table:
            print("REJECT")
            break

        stack.pop()
        rule=table[(top,curr)]
        if rule != 'e':
            for ch in reversed(rule):
                stack.append(ch)
            
        print(top, "->", rule)

    else:
        print("REJECTED")
        break
if not stack and intp[i-1]=='$':
    print("ACCEPTED")