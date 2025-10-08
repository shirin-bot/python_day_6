x=int(input())
l=[]
for i in range(x):
    i=int(input())
    l.append(i)
h=l[0]
ch=0
for j in l:
    if h!=j:
        ch+=1
        h=j
print(ch)