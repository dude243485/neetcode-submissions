# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def reverse (head : ListNode |None) -> ListNode | None :
    prev = None
    curr = head

    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        #find mid point
        slow = fast = head 
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        slow = reverse(slow) # reverse slow
        
        #slow should be correct at this point
        curr  = head
        while slow.next:
            curr.next, curr = slow, curr.next
            slow.next, slow = curr, slow.next





        