a=eval(input())
r=[]
for i in a:
    if r and r[-1][0]==i[0]:
        r[-1]=r[-1]+i[1:]
    else:
        r.append(i)
print("Initially the tuple is :",a)
print("Joined tuple :",tuple(r))
    
