from collections import defaultdict
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        d = defaultdict(list)
        visited = set()
        finished = set()
        self.count = 0
        for i, j in edges:
            d[i].append(j)
            d[j].append(i)
        def dfs(i, p):
            if i in finished:
                return True
            if i in visited:
                return False
            visited.add(i)
            for nei in d[i]:
                if nei == p:
                    continue
                if not dfs(nei, i):
                    return False
            visited.remove(i)
            finished.add(i)
            self.count += 1
            return True

        dfs(0, None)
        return self.count == n