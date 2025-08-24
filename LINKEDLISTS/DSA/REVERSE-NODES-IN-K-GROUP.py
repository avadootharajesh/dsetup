'''

Given a linked list, reverse it in groups of given size k.

Example:

1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 -> 8 -> 9 -> 10
k = 3

3 -> 2 -> 1 -> 6 -> 5 -> 4 -> 9 -> 8 -> 7 -> 10

'''


def reverseingroups(head, k):
    
    def reverse(head):
        prev = None
        curr = head
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev
    
    def findkth(head, k):
        while k > 0 and head:
            head = head.next
            k -= 1
        return head
    
    curr = head
    prev = None
    while curr:
        kth = findkth(curr, k)
        if not kth: 
            if prev:
                prev.next = curr
            return head
        
        next = kth.next
        kth.next = None
        
        kth = reverse(curr)
        if prev: prev.next = kth
        
        prev = curr
        curr = next
        
    return head