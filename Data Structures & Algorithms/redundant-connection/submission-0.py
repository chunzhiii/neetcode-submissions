class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        leaders = [i for i in range(n)]
        rank = [1] * n
        def find(node):
            parent = leaders[node - 1]
            while parent != leaders[parent]:
                leaders[node - 1] = leaders[leaders[parent]]
                parent = leaders[parent]
            return parent
        
        def union(n1, n2):
            leader_1 = find(n1) 
            leader_2 = find(n2)
            if leader_1 < leader_2:
                leaders[leader_1] = leader_2
            elif leader_1 > leader_2:
                leaders[leader_2] = leader_1
            else:
                return [n1, n2]
        
        for i, j in edges:
            res = union(i, j)
            if res:
                return res
