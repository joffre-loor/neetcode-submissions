# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        prev = None
        nxt = None
        while head:
            
            ptr = head.next
            temp = head
            head.next = prev
            prev = temp
            head = ptr

        return prev
