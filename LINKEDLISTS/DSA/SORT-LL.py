'''

Given a linked list, sort it in O(n log n) time and O(1) memory.

'''

class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

# Using Merge Sort

def mergeLists(head1, head2):
    dummy = Node(0)
    curr = dummy
    while head1 and head2:
        if head1.val <= head2.val:
            curr.next = head1
            head1 = head1.next
        else:
            curr.next = head2
            head2 = head2.next
        curr = curr.next
    
    if head1: curr.next = head1
    else: curr.next = head2
    return dummy.next

def findMid(head):
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

def mergeSort(head):
    if not head or not head.next: return head
    mid = findMid(head)
    left = head
    right = mid.next
    mid.next = None
    left = mergeSort(left)
    right = mergeSort(right)
    return mergeLists(left, right)