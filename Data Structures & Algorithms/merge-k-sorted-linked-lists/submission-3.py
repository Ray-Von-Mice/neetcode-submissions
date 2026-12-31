# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def divide(self, ls: List[Optional[ListNode]], left: int, right: int) ->Optional[ListNode]:
        if left > right:
            return None
        if left == right:
            return ls[left]
        # divide lists into two lists and merge them
        mid = left + (right - left) // 2
        left_list = self.divide(ls, left, mid)
        right_list = self.divide(ls, mid + 1, right)
        # return the merged list
        return self.MergeTwoLists(left_list, right_list)
    
    def MergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) ->Optional[ListNode]:
        dummy = ListNode(float('-inf'))
        curr = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        
        if list1:
            curr.next = list1
        else:
            curr.next = list2
        return dummy.next

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        n = len(lists)
        return self.divide(lists, 0, n - 1)