#selection sort

l=[10,3,2,20,5,15]
for ind1 in range(len(l)-1):
    least=ind1
    for ind2 in range(ind1 + 1,len(l)):
        if(l[least]>l[ind2]):
           least=ind2
    l[least],l[ind1]=l[ind1],l[least]
print(l)
