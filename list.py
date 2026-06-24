l=[1,1,4,3,2,5,6,]
res=[]
for i in range(len(l)):
    if l[i] not in res:
        res.append(l[i])
print("list after removing duplicates",res)
