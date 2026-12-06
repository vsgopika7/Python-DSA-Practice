arr=[1,3,5,2,2]
n=len(arr)
for i in range(n):
    ls=0
    rs=0
    for j in range(i):
        ls+=arr[j]
    for j in range(i+1,n):
        rs+=arr[j]
    if ls==rs:
        print(i)
        break;
else:
    print(-1)
#-------------method-2---------------

arr1=[1,3,5,2,2]
total=sum(arr1)
leftSum=0
for i in range(len(arr1)):
    rightSum=total-leftSum-arr1[i]
    if leftSum==rightSum:
        print(i)
        break
    else:
        leftSum+=arr[i]
else:
    print(-1)
