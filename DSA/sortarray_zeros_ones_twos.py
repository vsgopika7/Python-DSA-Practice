arr = [0, 2, 0, 1, 2, 0, 1, 0]

low = 0
mid = 0
high = len(arr) - 1

while mid <= high:

    if arr[mid] == 0:
        arr[low], arr[mid] = arr[mid], arr[low]
        low += 1
        mid += 1

    elif arr[mid] == 1:
        mid += 1

    else:
        arr[mid], arr[high] = arr[high], arr[mid]
        high -= 1

print(arr)


#--------------------method*2---------------------
arr = [0, 2, 0, 1, 2, 0, 1, 0]

zeros = arr.count(0)
ones = arr.count(1)
twos = arr.count(2)

result = [0] * zeros + [1] * ones + [2] * twos

print(result)
