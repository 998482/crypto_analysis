'''ask=input("Enter the string")
count=1
unique=0
for i in range(0,len(ask)):
    count=1
    for j in range(0,len(ask)):
        if(i!=j and ask[i]==ask[j]):
            count+=1
    if count==1:
        print(ask[i])
        unique+=1
print("Unique character",unique)'''
'''n=int(input("Enter elements to be enter in a list"))
l=[]
for i in range(0,n):
    v=int(input())
    l.append(v)
s=set()
for i in l:
    s.add(i)
print(s)'''

n=int(input("Enter elements to be enter in a list"))
l=[]
for i in range(0,n):
    v=int(input())
    l.append(v)

n2=int(input("Enter elements to be enter in a list"))
l2=[]
for i in range(0,n2):
    v2=int(input())
    l2.append(v2)
if l<l2:
    for i in range(0,len(l2)):
        if l2[i]==l[i]



