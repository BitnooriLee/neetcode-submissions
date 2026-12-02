class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        #find parent 
        parent = list(range(len(edges)+1))

        def find(a):
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a

        #union 

        for s,d in edges:
            ps,pd = find(s), find(d)
            if ps == pd:
                return [s,d]
            parent[ps] = pd 

        return [-1,-1]