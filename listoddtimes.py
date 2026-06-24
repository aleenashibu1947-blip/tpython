l=[1,1,1,2,4,4,4,5,6]
print(len(l))
res=[]
for i in range(len(l)):
    if l[i] not in res and l.count(l[i])%2!=0:
        res.append(l[i])
