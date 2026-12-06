arr1=[2,3,-2,6,5,-2,-2]
arr=[2,-3,-1,0,-2,6,5]
max_prod=0

for i in range(len(arr)):
    product=1
    for j in range(i,len(arr)):
        product*=arr[j]

        max_prod=max(max_prod,product)
        
print(max_prod)
#-----------

arr2=[2,3,0,6,5,-2,-2]

left_prod=1
right_prod=1
maximum=0
n=len(arr2)

for i in range(n):
    if left_prod==0:
        left_product=1
    if right_prod==0:
        right_prod=1
    left_prod*=arr2[i]
    right_prod*=arr2[n-1-i]

    maximum=max(maximum,left_prod,right_prod)
print(maximum)
