# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(float('inf'))
        dummy.next = head
        slow, fast = dummy, dummy
        # slow, fast have n nodes in between
        for i in range(n):
            fast = fast.next
        # fast reach the end while moving forward together, slow will stop before the target(remove) node
        while fast.next:
            slow = slow.next
            fast = fast.next
        
        tmp = slow.next
        slow.next = tmp.next if tmp else None
        return dummy.next
