# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        elif not list2:
            return list1
        
        dummy = ListNode()    #create dummy node
        tail = dummy          #marks end of the merged list

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1        # take the smaller node
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next             # move tail forward

            # One list ran out; the other is already sorted, so attach what's left
        tail.next = list1 or list2

        return dummy.next                # dummy itself is just the placeholder
            
            
        