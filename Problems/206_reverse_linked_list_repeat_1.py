class ListNode:
    def __init__(self, val=0, next = None):
        self.val = val
        self.next = next

def reverse_list(head):
    prev = None
    current = head

    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev


head = ListNode(1,(ListNode(2,ListNode(3))))
new_head = reverse_list(head)

current = new_head
while current is not None:
    print(current.val)
    current = current.next


print(reverse_list(None))