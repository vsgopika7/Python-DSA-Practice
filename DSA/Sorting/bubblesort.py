#bubble sort

l=[10,3,2,20,5,15]
for ind1 in range(len(l)-1):
    for ind2 in range(len(l)-ind1-1):
        if(l[ind2]>l[ind2+1]):
            l[ind2],l[ind2+1]=l[ind2+1],l[ind2]
print(l)
           
