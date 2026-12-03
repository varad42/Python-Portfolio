class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val       # box 1: the value
        self.next = next     # box 2: which node comes after me
head = ListNode(4,ListNode(7,ListNode(1,ListNode(9))))

def count_nodes(head):
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count

def total_values(head):
    total_count = 0
    current = head
    while current is not None:
        total_count += current.val
        current = current.next
    return total_count

def last_Value(head):
    current = head
    while current.next is not None:
        current = current.next
    return current.val

def max_value(head):
    biggest = head.val
    current = head
    while current is not None:
        if current.val > biggest:
            biggest = current.val
        current = current.next
    return biggest

print(count_nodes(head))
print(total_values(head))
print(last_Value(head))
print(max_value(head))