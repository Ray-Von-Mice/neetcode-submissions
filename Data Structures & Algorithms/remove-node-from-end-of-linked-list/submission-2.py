# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head:
            return None
        curr, sz = head, 0
        while curr:
            sz += 1
            curr = curr.next
        if sz - n == 0:
            return head.next
        i, slow, fast = sz - n, None, head
        while i != 0:
            i -= 1
            slow = fast
            fast = fast.next
        
        tmp = fast.next if fast.next else None
        fast.next = None
        slow.next = tmp
        return head
