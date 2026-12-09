a = [1, 2, 5, 7]
b = [3, 4, 8, 9]

result = a + b
result.sort()

print(result)
#----------two pointers method---------------

a = [1, 2, 5, 7]
b = [3, 4, 8, 9]

i = 0
j = 0

result = []

while i < len(a) and j < len(b):

    if a[i] < b[j]:
        result.append(a[i])
        i += 1

    else:
        result.append(b[j])
        j += 1

while i < len(a):
    result.append(a[i])
    i += 1

while j < len(b):
    result.append(b[j])
    j += 1

print(result)

