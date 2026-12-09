# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        #head인걸 제거하는 경우
        dummy = ListNode(0,head)
        
        slow,fast = dummy, dummy
        for _ in range(n):
            fast = fast.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next 

        prev = slow
        prev.next = slow.next.next

        return dummy.next
        
        
        
        