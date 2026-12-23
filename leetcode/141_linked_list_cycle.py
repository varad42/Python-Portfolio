# header: "set of visited NODES (not values); seen again → cycle", Time O(n), Space O(n)
class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next
def hasCycle(head):
    store = set()
    current = head
    while current is not None:
        if current in store:
            return True
        else:
            store.add(current)
            current = current.next
    return False

d = ListNode(-4)
c = ListNode(0, d)
b = ListNode(2, c)
a = ListNode(3, b)

d.next = b

print(hasCycle(a))                                      # True
print(hasCycle(ListNode(1, ListNode(1, ListNode(2)))))  # False
print(hasCycle(None))                                   # False


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def hasCycle(head):
    fast = head
    slow = head

    while fast and fast.next:
        fast = fast.next.next
        slow = slow.next

        if fast == slow:
            return True
    return False


d = ListNode(-4)
c = ListNode(0, d)
b = ListNode(2, c)
a = ListNode(3, b)
d.next = b                       # creates the cycle

print(hasCycle(a))                                      # True
print(hasCycle(ListNode(1, ListNode(1, ListNode(2)))))  # False
print(hasCycle(None))                                   # False
print(hasCycle(ListNode(1)))                            # False












# current = a
# steps = 0
#
# while current is not None :
#     print(current.val)
#     current = current.next
#     steps += 1