# clone a linked list with random pointers

class node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

def clone(head):
    
    if not head: return None
    
    curr = head
    
    while curr:
        nd = node(curr.val)
        nd.next = curr.next
        curr.next = nd
        curr = nd.next
        
    # curr = head
    # while curr:
    #     if curr.random: curr.next.random = curr.random.next
    #     curr = curr.next.next
    
    curr = head
    newhead = head.next
    while curr:
        if curr.random: curr.next.random = curr.random.next
        nd = curr.next.next
        if nd: curr.next.next = nd.next
        curr.next = nd
        curr = curr.next
        
    
    
    return newhead
    

head = node(1)
head.next = node(2)
head.next.next = node(3)
head.next.next.next = node(4)
head.next.next.next.next = node(5)

newhead = clone(head)