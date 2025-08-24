# Singly Linked List Implementation

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)
    

class LinkedList:
    def __init__(self):
        self.head = None

    def __iter__(self):
        curr = self.head
        while curr:
            yield curr
            curr = curr.next

    def __str__(self):
        values = [str(x) for x in self]
        return ' -> '.join(values)
    
    def insertleft(self, data):
        newnode = Node(data)
        newnode.next = self.head
        self.head = newnode

    def insertright(self, data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = newnode

    def insertmiddle(self, data, position):
        newnode = Node(data)
        curr = self.head
        if position == 0:
            newnode.next = curr
            self.head = newnode
            return
        for i in range(position - 1):
            curr = curr.next
        newnode.next = curr.next
        curr.next = newnode

    def deleteleft(self):
        if self.head is None:
            return
        self.head = self.head.next

    def deleteright(self):
        if self.head is None:
            return
        curr = self.head
        while curr.next.next:
            curr = curr.next
        curr.next = None

    def deletemiddle(self, position):
        if self.head is None:
            return
        curr = self.head
        if position == 0:
            self.head = curr.next
            curr = None
            return
        for i in range(position - 1):
            curr = curr.next
        curr.next = curr.next.next
        curr = None

    def search(self, data):
        curr = self.head
        while curr:
            if curr.data == data:
                return True
            curr = curr.next
        return False

    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev

    
    