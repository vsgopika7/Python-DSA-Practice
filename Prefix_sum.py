#----------find prefix sum in the same array inplace method----
arr=[2,4,6,8,10]

for i in range(1,len(arr)):
    arr[i]=arr[i]+arr[i-1]
print(arr)

#------------in another array--------

arr1=[2,4,6,8,10]

prefix=[0]*len(arr)
prefix[0]=arr1[0]
for i in range(1,len(prefix)):
    prefix[i]=prefix[i-1]+arr1[i]
print(prefix)


#-----------------sum of range in prefix---------------

left=int(input('enter start index:'))
right=int(input('enter end index:'))
result=0

if left==0:
    result=prefix[right]
else :
    result=prefix[right]-prefix[left-1]
print(result)
