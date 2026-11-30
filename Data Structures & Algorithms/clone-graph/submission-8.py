"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        oldToNew = {}
        def dfs(cur): # cur의 copy를 return 해줌 
            if cur in oldToNew:
                return oldToNew[cur]
            #node만들기 
            copy = Node(cur.val)
            oldToNew[cur] = copy
            #neighbors 붙이기 
            for nxt in cur.neighbors:
                copy.neighbors.append(dfs(nxt)) #nxt가 아니라 nxt의 copy 를 붙임 
            return copy 

        return dfs(node)
        