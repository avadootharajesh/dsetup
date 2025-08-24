'''

Given a linked list, remove the middle node and return the head of the modified linked list.

'''


def deleteMiddle(head):
    if not head or not head.next: return None
    slow = head
    fast = head.next.next if head.next else None
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    slow.next = slow.next.next
    return head
    