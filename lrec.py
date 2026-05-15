n = int(input("Enter number of productions :"))

for _ in range(n):
    p = input("Enter Expression :")
    left,right=p.split('->')
    rules=right.split('|')

    alpha=[]
    beta=[]
    
    for r in rules:
        if r.startswith(left):
            alpha.append(r[len(left):])
        else:
            beta.append(r)
            
    if alpha:
        print(left+"->"+"|".join(b+left+"'" for b in beta))
        print(left+"'"+"->"+"|".join(a+left+"'" for a in alpha) + '|e')
    else:
        print(left+"->"+right)