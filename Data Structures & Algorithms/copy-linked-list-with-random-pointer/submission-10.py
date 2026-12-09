"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        #dic[노드] = 새노드 만듬
        oldToNew = {None:None} #노드가 없을때도 고려?
        cur = head
        while cur:
            oldToNew[cur] = Node(cur.val)
            cur = cur.next
        
        cur = head
        # 새노드의 next, random 연결 
        while cur:
            new = oldToNew[cur]
            new.next = oldToNew[cur.next]
            new.random = oldToNew[cur.random]
            cur = cur.next 

        # head에 해당하는 새도느 리턴 
        return oldToNew[head]