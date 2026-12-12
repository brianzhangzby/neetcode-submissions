# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        for i, ll in enumerate(lists):
            if ll:
                heap.append((ll.val, i, ll))
        
        heapq.heapify(heap)
        
        dummy = ListNode(-99999)
        curr = dummy

        while heap:
            val, index, ll = heapq.heappop(heap)
            newnode = ListNode(val)
            curr.next = newnode
            if ll.next:
                heapq.heappush(heap, (ll.next.val, index, ll.next))
            curr = curr.next
        
        return dummy.next

