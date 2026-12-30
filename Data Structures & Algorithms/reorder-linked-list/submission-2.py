# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        slow, fast = head, head.next
        # halves from slow
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        sec = slow.next
        slow.next = None
        # reverse second half, prev will be the new head afterwards
        prev, nxt = None, None
        while sec:
            nxt = sec.next
            sec.next = prev
            prev = sec
            sec = nxt
        
        # merge original first with reversed second
        list1, list2 = head, prev
        while list1 and list2:
            tmp1, tmp2 = list1.next, list2.next
            list1.next = list2
            list2.next = tmp1
            list1 = tmp1
            list2 = tmp2
            