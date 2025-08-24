# Doubly Linked List Implementation

class Node:

    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

    def __str__(self):
        return str(self.data)
    

class DoublyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def __iter__(self):
        curr = self.head
        while curr:
            yield curr
            curr = curr.next

    def __str__(self):
        values = [str(x) for x in self]
        return ' -> '.join(values)

    def __len__(self):
        return self.length

    def insertleft(self, data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
            self.tail = newnode
        else:
            newnode.next = self.head
            self.head.prev = newnode
            self.head = newnode
        self.length += 1

    def insertright(self, data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
            self.tail = newnode
        else:
            self.tail.next = newnode
            newnode.prev = self.tail
            self.tail = newnode
        self.length += 1
        
    def insertmiddle(self, data, position):
        newnode = Node(data)
        curr = self.head
        if position == 0:
            self.insertleft(data)
            return
        for i in range(position - 1):
            curr = curr.next
        newnode.next = curr.next
        curr.next = newnode
        newnode.prev = curr
        if newnode.next:
            newnode.next.prev = newnode
        self.length += 1

    def deleteleft(self):
        if self.head is None:
            return
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        self.length -= 1
        
    def deleteright(self):
        if self.head is None:
            return
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        self.length -= 1
        
    def deletemiddle(self, position):
        if self.head is None:
            return
        curr = self.head
        if position == 0:
            self.head = curr.next
            self.head.prev = None
            curr = None
            return
        for i in range(position - 1):
            curr = curr.next
        curr.next = curr.next.next
        curr.next.prev = curr
        curr = None
        self.length -= 1

    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev
    
    def search(self, data):
        curr = self.head
        while curr:
            if curr.data == data:
                return True
            curr = curr.next
        return False
    
    def clear(self):
        self.head = None
        self.tail = None
        self.length = 0

    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=' -> ')
            curr = curr.next
        print('None')
        print('Length:', self.length)

    def reverse_display(self):
        curr = self.tail
        while curr:
            print(curr.data, end=' -> ')
            curr = curr.prev
        print('None')
        print('Length:', self.length)
        
    