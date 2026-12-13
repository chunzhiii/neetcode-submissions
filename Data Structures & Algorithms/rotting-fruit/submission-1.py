from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        self.num_fresh = 0
        q = deque()
        visited = set()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    self.num_fresh += 1
                if grid[i][j] == 2:
                    q.append((i, j))
        if self.num_fresh == 0:
            return 0
        def update(i, j):
            if i < 0 or i >= rows or j < 0 or j >= cols or (i, j) in visited or grid[i][j] != 1:
                return
            visited.add((i, j))
            self.num_fresh -= 1
            q.append((i, j))
        
        t = 0
        while q:
            for _ in range(len(q)):
                i, j = q.popleft()
                update(i + 1, j)
                update(i - 1, j)
                update(i, j + 1)
                update(i, j - 1)
            t += 1
            if self.num_fresh == 0:
                return t
        return -1

