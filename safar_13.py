n,k=map(int,input().split())
min_a=0
l=[]
for i in range(n):
    a,b,x=map(int,input().split())
    if k>x:
        l.append((k-x)*b+a)
    else:
        l.append(a)
min_a=min(l)
m=l.index(min_a)
print(m+1)

    
