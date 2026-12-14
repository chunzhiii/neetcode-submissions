class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
    
        rows = len(heights)
        cols = len(heights[0])
        res = []
        intermidiate_success = set()
        def dfs(i, j, val):
            if i < 0 or j < 0:
                self.pacific = True
                return
            if i >= rows or j >= cols:
                self.atlantic = True
                return
            if (i, j) in self.visited or val < heights[i][j]:
                return
            if self.pacific and self.atlantic:
                return
            self.visited.add((i, j))
            cur = heights[i][j]
            dfs(i + 1, j, cur)
            dfs(i - 1, j, cur)
            dfs(i, j + 1, cur)
            dfs(i, j - 1, cur)
        
        for i in range(rows):
            for j in range(cols):
                self.pacific = False
                self.atlantic = False
                self.visited = set()
                dfs(i, j, heights[i][j])
                if self.pacific and self.atlantic:
                    res.append([i, j])
        return res