def add(a):
    r=[]
    for i in a:
        if i%2!=0:
            i+=5
            r.append(i)
        elif i%2==0:
            i+=10
            r.append(i)
    print(r)        
