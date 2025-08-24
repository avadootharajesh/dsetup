'''

Given a linked list that contains only 0, 1, and 2. Sort the linked list in O(n) time and O(1) memory.

'''


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def sortList(head):
    zero = Node(-1)
    one = Node(-1)
    two = Node(0)
    zerotail = zero
    onetail = one
    twotail = two
    while head:
        if head.data == 0:
            zerotail.next = head
            zerotail = zerotail.next
        elif head.data == 1:
            onetail.next = head
            onetail = onetail.next
        else:
            twotail.next = head
            twotail = twotail.next
        head = head.next
    twotail.next = None
    zerotail.next = one.next if one.next else two.next
    onetail.next = two.next
    return zero.next