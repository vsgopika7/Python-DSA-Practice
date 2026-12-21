
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create nodes
n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)
n5 = Node(50)
# Connect nodes
n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n5
head = n1


# Display linked list
def display(head):
    ptr = head
    while ptr:
        print(ptr.data, end=" -> ")
        ptr = ptr.next
    print("None")


# Count nodes
def count_nodes(head):
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count

# Search element
def search(head, target):
    current = head
    while current:
        if current.data == target:
            return True
        current = current.next
    return False

#the Maximum Element in a Linked List
def find_maximum(head):
    if head is None:
        return None
    current = head
    maximum = current.data
    while current:
        if current.data > maximum:
            maximum = current.data
        current = current.next
    return maximum
# sum of nodes
def sum_nodes(head):
    total_sum = 0
    current = head
    while current:
        total_sum += current.data
        current = current.next
    return total_sum

## middle of nodes
def middle_node(head):
    count=count_nodes(head)
    current=head
    middle=count//2
    for i in range(middle):
        current=current.next
    return current.data

# Nth node from the beginning
def find_nth_node(head, n):
    if n <= 0:
        return None
    current = head
    count = 1
    while current:
        if count == n:
            return current.data
        current = current.next
        count += 1
    return None
# Nth node from the end
def nth_from_end(head, n):

    if head is None or n <= 0:
        return None

    # Calculate length
    length=count_nodes(head)
    if n > length:
        return None

    # Calculate position from beginning
    position = length - n + 1
    current = head
    count = 1

    while count < position:
        current = current.next
        count += 1
    return current.data
#length without__len__()
def length(head):
    return count_nodes(head)
# Function calls
# Count nodes
display(head)
print("Number of nodes:", count_nodes(head))

# Search element
if search(head, 30):
    print("Element found")
else:
    print("Element not found")

#the Maximum Element in a Linked List
print('Maximum element:',find_maximum(head))

# sum of nodes
print("Sum of all nodes",sum_nodes(head))

# middle nodes
print("Middle Node :",middle_node(head))

# Nth node from the beginning
print('nth node from beginning :',find_nth_node(head, 3))

# Nth node from the end
print('nth node from end :',nth_from_end(head, 2))

#length without__len__()
print("Length of the List",length(head))
