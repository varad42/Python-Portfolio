# header "middle (fast/slow) → cut + reverse 2nd half (#206) → weave (like #21)", Time O(n), Space O(1)
class ListNode:
    def __init__(self, val=0,next = None):
        self.val = val
        self.next = next


def reorderList(h):
    slow = h
    fast = h

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    second_list = slow.next
    slow.next = None
    prev = None

    while second_list:
        next_node = second_list.next
        second_list.next = prev
        prev = second_list
        second_list = next_node

    first = h
    second = prev

    while second:
        temp1 = first.next
        temp2 = second.next

        first.next = second
        second.next = temp1

        first = temp1
        second = temp2

    return h

def print_list(head):
    while head:
        print(head.val, end=" ")
        head = head.next
    print()

h = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
reorderList(h)
print_list(h)        # 1 5 2 4 3

h2 = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
reorderList(h2)
print_list(h2)       # 1 4 2 3