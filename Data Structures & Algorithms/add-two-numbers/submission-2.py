# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        #[1,2]
        #[1]
        carry = 0
        digit1 = l1
        digit2 = l2
        dummyNode = ListNode()
        prev = dummyNode

        while digit1 or digit2 or carry:
            d1 = digit1.val if digit1 else 0
            d2 = digit2.val if digit2 else 0
            summ = d1 + d2 + carry 
            res = summ % 10
            carry = summ // 10
            resNode = ListNode(res)
            prev.next = resNode
            prev = resNode
            digit1 = digit1.next if digit1 else None
            digit2 = digit2.next if digit2 else None
        
        resNode.next = None
        return dummyNode.next