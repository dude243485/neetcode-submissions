# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode()
        dummy = res
        carry = 0

        c1, c2 = l1, l2
        while c1 or c2 or carry:
            val1 = c1.val if c1 is not None else 0
            val2 = c2.val if c2 is not None else 0
            newVal = (val1 + val2 + carry) % 10
            carry = (val1 + val2 + carry) // 10
            dummy.next = ListNode(newVal)
            dummy = dummy.next

            c1 = c1.next if c1 else c1
            c2 = c2.next if c2 else c2

        
        return res.next
        