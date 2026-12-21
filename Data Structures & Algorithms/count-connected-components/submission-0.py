from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        d = defaultdict(list)
        visited = set()
        for i, j in edges:
            d[i].append(j)
            d[j].append(i)
        res = 0
        
        def dfs(i, p):
            if i in visited:
                return
            visited.add(i)
            for nei in d[i]:
                if nei == p:
                    continue
                dfs(nei, p)
        for i in range(n):
            if i not in visited:
                res += 1
                dfs(i, None)
        return res