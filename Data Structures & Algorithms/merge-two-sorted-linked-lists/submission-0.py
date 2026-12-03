# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        l1 = list1
        l2 = list2

        while l1 and l2:
            if l1.val < l2.val:
                dummy.next = l1
                dummy = dummy.next
                l1 = l1.next

            else:
                dummy.next = l2
                dummy = dummy.next
                l2 = l2.next
        
        if l1:
            while l1:
                dummy.next = l1
                dummy = dummy.next
                l1 = l1.next

        if l2:
            while l2:
                dummy.next = l2
                dummy = dummy.next
                l2 = l2.next
        
        return tail.next