# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        print(head.next)
        if not head.next:
            return
        s = head
        f = s.next.next

        while f:
            f = f.next.next if f.next else f.next
            s = s.next

        prev = None
        cur = s.next   
        s.next = None 

        while cur:
            temp = cur.next
            cur.next = prev
            prev = cur
            cur = temp

        n1 = head
        n2 = prev

        while n2:
            next1, next2 = n1.next, n2.next
            n1.next = n2
            n2.next = next1
            n1, n2 = next1, next2

            

        