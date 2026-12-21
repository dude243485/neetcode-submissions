# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next



class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head 
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        #reverse 
        prev = None
        while slow:
            slow.next, prev, slow = prev, slow, slow.next

        curr, second = head, prev
        while second.next:
            curr.next, curr = second, curr.next
            second.next, second = curr, second.next





        