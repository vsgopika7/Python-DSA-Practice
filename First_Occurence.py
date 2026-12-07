arr= [10,20,20,20,30,40,50]
for i in range(len(arr)):
    if arr.count(arr[i])>1:
        print(i)
        break
else:
    print(-1)
#--------------------------------------

arr = [10, 20, 20, 20, 30, 40, 50]

seen = set()

for i in range(len(arr)):

    if arr[i] in seen:
        print(arr.index(arr[i]))
        break

    seen.add(arr[i])

else:
    print(-1)
