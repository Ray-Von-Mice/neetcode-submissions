# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        
        nodeList = []
        curr = head
        while curr:
            nodeList.append(curr)
            curr = curr.next
        
        left, right = 0, len(nodeList) - 1
        while left < right:
            nodeList[left].next = nodeList[right]
            left += 1
            if left == right:
                break
            nodeList[right].next = nodeList[left]
            right -= 1
        nodeList[left].next = None