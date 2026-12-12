# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        current = head
        length = 0
        while current:
            length += 1
            current = current.next

        if length == n:
            return head.next
        
        before = length - n

        new = head
        for i in range(before-1):
            new = new.next

        new.next = new.next.next
        return head
        

