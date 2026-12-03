# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s = head
        f = s.next

        #[1,2,3,4]
        #[1,2,3,4,5]
        while f:
            s = s.next
            if f.next:
                f = f.next.next
            else:
                f = f.next
        
        prev = None
        actual = s.next
        s.next = None

        #[1,2]
        while actual:
            temp = actual.next
            actual.next = prev
            prev = actual
            actual = temp

        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2
        

        

        
        