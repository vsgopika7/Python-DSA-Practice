a = [1, 2, 3, 4, 4, 5, 5, 6]
i=0

for j in range(1,len(a)):
    if a[i]!=a[j]:
        i+=1
        a[i]=a[j]
    
result=a[:i+1]
print(result)
#=========================


a = [1, 2, 3, 4, 4, 5, 5, 6]

i = 0
result = [a[0]]

for j in range(1, len(a)):
    if a[i] != a[j]:
        result.append(a[j])
        i = j


print("Original:", a)
print("Result:", result)
