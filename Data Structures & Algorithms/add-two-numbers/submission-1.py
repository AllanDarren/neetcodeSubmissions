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
        summ = digit1.val + digit2.val + carry
        res = summ % 10
        carry = summ // 10
        prev = ListNode(res)
        digit1 = digit1.next
        digit2 = digit2.next
        head = prev
        resNode = prev

        while digit1 and digit2:
            summ = digit1.val + digit2.val + carry
            res = summ % 10
            carry = summ // 10
            resNode = ListNode(res)
            prev.next = resNode
            prev = resNode
            digit1 = digit1.next
            digit2 = digit2.next
        
        
        
        while digit1:
            summ = digit1.val + carry
            res = summ % 10
            carry = summ // 10
            resNode = ListNode(res)
            prev.next = resNode
            prev = resNode
            digit1 = digit1.next

        while digit2:
            summ = digit2.val + carry
            res = summ % 10
            carry = summ // 10
            resNode = ListNode(res)
            prev.next = resNode
            prev = resNode
            digit2 = digit2.next

        if carry:
            resNode = ListNode(carry)
            prev.next = resNode
        resNode.next = None
        return head



        
        
        