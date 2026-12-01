
def mergeTwoLists(l1, l2):
    i = 0
    dummy = Listnode(-1)
    current = dummy
    while l1 and l2:
        if l1.val <= l2.val:
            current.next = l1



l1 = ListNode(1, ListNode(2, ListNode(4)))
l2 = ListNode(1, ListNode(3, ListNode(4)))
merged = mergeTwoLists(l1, l2)
print(merged)