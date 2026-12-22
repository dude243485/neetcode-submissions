# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
def reverse(head : ListNode | None) -> ListNode | None:
    prev, curr = None, head
    while curr:
        curr.next, prev, curr = prev, curr, curr.next
    return prev



class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        head = reverse(head);
        dummy = ListNode()
        dummy.next = head 
        prev, curr = None, dummy
        for _ in range(n):
            prev, curr = curr, curr.next
        
        if not prev : return None
        prev.next = curr.next
        return reverse(dummy.next);

        
            

        
        