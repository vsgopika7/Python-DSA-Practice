''' ----------------------------using stack-----------------------'''

def reverse_stack(arr, k):
    stack = []

    for i in range(k):
        stack.append(arr[i])

    for i in range(k):
        arr[i] = stack.pop()

    return arr


arr = list(map(int, input("Enter elements: ").split()))
k = int(input("Enter k: "))

if 0 <= k <= len(arr):
    print(reverse_queue(arr, k))
else:
    print("Invalid k")


''' ----------------------------using queue-----------------------'''

from collections import deque

def reverse_queue(arr, k):
    q = deque(arr[:k])

    temp = []

    while q:
        temp.append(q.popleft())

    for i in range(k):
        arr[i] = temp.pop()

    return arr


arr = list(map(int, input("Enter elements: ").split()))
k = int(input("Enter k: "))

if 0 <= k <= len(arr):
    print(reverse_queue(arr, k))
else:
    print("Invalid k")
