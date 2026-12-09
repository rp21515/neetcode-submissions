class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        curr = self.head 
        for _ in range(index):
            curr = curr.next
        return curr.val if curr else -1

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index > self.size:
            return
        if index < 0:
            index = 0
        new_node = ListNode(val)
        dummy = ListNode(0, self.head)
        prev = dummy
        for _ in range(index):
            prev = prev.next
        new_node.next = prev.next
        prev.next = new_node
        self.head = dummy.next
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        dummy = ListNode(0, self.head)
        prev = dummy    
        for _ in range(index):
            prev = prev.next
        if prev.next:
            prev.next = prev.next.next
        self.head = dummy.next
        self.size -= 1