from collections import defaultdict
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        course_taken = set()
        d = defaultdict(list)
        for c, p in prerequisites:
            d[c].append(p)
        visited = set()
        def dfs(i):
            if not d[i]:
                if i not in course_taken:
                    course_taken.add(i)
                    res.append(i)
                return True
            if i in visited:
                return False
            visited.add(i)
            for p in d[i]:
                if not dfs(p):
                    return False
            d[i] = []
            visited.remove(i)
            if i not in course_taken:
                course_taken.add(i)
                res.append(i)
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return []
        return res
        