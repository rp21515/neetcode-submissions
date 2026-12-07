# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head):
        # Base case: empty list or a single node is already reversed
        if not head or not head.next:
            return head

        # Trust the recursion: reverse everything after head
        new_head = self.reverseList(head.next)

        # head.next is now the tail of the reversed part,
        # so make it point back at head
        head.next.next = head
        head.next = None        # head becomes the new tail

        return new_head         # same new_head passes up unchanged
