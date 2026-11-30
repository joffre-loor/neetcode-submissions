# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        dummy = ListNode(0, None)
        res = dummy

        while list1 and list2:
            if list1.val < list2.val:
                tmp = list1.next
                dummy.next = list1
                list1.next = None
                list1 = tmp
            else:
                tmp = list2.next
                dummy.next = list2
                list2.next = None
                list2 = tmp
            dummy = dummy.next
        
        if list1 and not list2:
            dummy.next = list1
        elif list2 and not list1:
            dummy.next = list2

        return res.next