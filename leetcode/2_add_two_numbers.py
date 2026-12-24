# olumn addition: digit = total % 10, carry = total // 10; loop while l1 or l2 or carry"
class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

def addTwoNumbers(l1, l2):
    dummy = ListNode(0)
    current = dummy
    carry = 0
    while l1 or l2 or carry:
        if l1:
            a = l1.val
        else:
            a = 0
        if l2:
            b = l2.val
        else:
            b = 0

        total = a + b + carry
        current.next = ListNode(total % 10)
        carry = total // 10
        current = current.next
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next
    return dummy.next


def print_list(head):
    current = head
    while current is not None:
        print(current.val)
        current = current.next


print_list(addTwoNumbers(ListNode(2, ListNode(4, ListNode(3))),
                         ListNode(5, ListNode(6, ListNode(4)))))   # 7 0 8
print_list(addTwoNumbers(ListNode(5), ListNode(5)))               # 0 1
print_list(addTwoNumbers(ListNode(9, ListNode(9)), ListNode(1)))  # 0 0 1