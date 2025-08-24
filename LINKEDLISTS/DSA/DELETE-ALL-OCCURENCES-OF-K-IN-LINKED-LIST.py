'''

Given a linked list, delete all nodes with value k. ( in DLL )

'''

def deleteKNodes(head, k):
    
    while head and head.val == k: head = head.next
    if head: head.prev = None
    
    curr = head
    while curr:
        while curr.next and curr.next.val == k:
            curr.next = curr.next.next
        curr = curr.next
    
    return head
    