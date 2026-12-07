arr = [10, 20, 20, 20, 30, 40, 50]

for i in range(len(arr) - 1, -1, -1):
    if arr.count(arr[i]) > 1:
        print(i)
        break
else:
    print(-1)

#--------------------------------

arr1=[10, 20, 20, 20, 30, 40, 50]
seen=set()
result=-1
for num in arr:
    if arr.count(num) > 1:
        result= arr.index(num)
print(result)
