arr = [1, 0, 6, 8, 0, 1, 2, 0]

j = 0

for i in range(len(arr)):

    if arr[i] != 0:
        arr[j] = arr[i]
        j += 1

while j < len(arr):
    arr[j] = 0
    j += 1

print(arr)

#--------swapping-------------

arr = [1, 0, 6, 8, 0, 1, 2, 0]

j = 0

for i in range(len(arr)):

    if arr[i] != 0:
        arr[i], arr[j] = arr[j], arr[i]
        j += 1

print(arr)
