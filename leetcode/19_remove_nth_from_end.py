class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def make(arr):
    dummy = Node(0)
    current = dummy

    for x in arr:
        current.next = Node(x)
        current = current.next
    return dummy.next

def print_list(head):
    while head:
        print(head.val, end=" ")
        head = head.next
    print()


def removeNthFromEnd(listnode, n):
    dummy = Node(0)
    dummy.next = listnode
    slow = dummy
    fast = dummy

    for i in range(n+1):
        fast = fast.next
    while fast:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next

    return dummy.next

def removeNthFromEnd(head, n):
    length = 0
    temp = head

    while temp:
        length += 1
        temp = temp.next

    dummy = Node(0)
    dummy.next = head
    current = dummy

    for i in range(length - n):
        current = current.next

    current.next = current.next.next

    return dummy.next

print_list(removeNthFromEnd(make([1,2,3,4,5]), 2))   # 1 2 3 5
print_list(removeNthFromEnd(make([1,2]), 1))         # 1
print_list(removeNthFromEnd(make([1,2]), 2))         # 2
print_list(removeNthFromEnd(make([1]), 1))           # (nothing)