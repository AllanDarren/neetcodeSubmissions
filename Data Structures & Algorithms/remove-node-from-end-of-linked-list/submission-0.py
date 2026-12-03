# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        l = head
        r = head

        shift = n
        while shift != 0:
            r = r.next
            shift -= 1
        if not r:
            return head.next
        while r:
            prev = l
            l = l.next
            r = r.next

        prev.next = prev.next.next
        return head

        
        




        