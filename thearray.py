#second larg element in array
l=[1,2,3,4,5,6,7,8,1,1]


d={}
for i in l:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)
max1,max2=0,0
element=0
for i in d:
    if d[i]>max1:
        max1=d[i]
        element1=i
print(element1)
if d[i]>max2:
    max2=d[i]
    element2=i
print(element2)

