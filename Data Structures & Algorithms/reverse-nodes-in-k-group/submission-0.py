# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:

    def kthnode(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        
        if k > 0:
            return None
        return curr

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        groupPrev = dummy
    
        while True:
            kthnode = self.kthnode(groupPrev, k)
            if not kthnode:
                break
            nextgroup = kthnode.next

            prev, curr = kthnode.next, groupPrev.next
            while curr != nextgroup:
                nextnode = curr.next
                curr.next = prev
                prev = curr
                curr = nextnode
            
            tmp = groupPrev.next
            groupPrev.next = kthnode
            groupPrev = tmp
        return dummy.next



        

    
    