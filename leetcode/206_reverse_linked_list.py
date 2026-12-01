# save next → point back → move prev → move current; return prev", Time O(n), Space O(1)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# build 1 → 2 → 3
head = ListNode(1, ListNode(2, ListNode(3)))

def reverseList(head):
    prev = None
    current = head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev

new_head = reverseList(head)

current = new_head
while current is not None:
    print(current.val)
    current = current.next