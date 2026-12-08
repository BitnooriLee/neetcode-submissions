# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #fist half
        slow,fast = head,head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        #reverse
        
        
        prev = None
        cur = slow.next 
        slow.next= None #이렇게하면 l2가 None이 되지않나 

        while cur:
            tmp = cur.next
            cur.next = prev
            prev = cur
            cur = tmp
        l2 = prev 
        
        l1 = head
        # merge
        while l2:
            tmp = l1.next
            l1.next = l2
            tmp2 = l2.next
            l2.next = tmp

            l1 = tmp
            l2 = tmp2

