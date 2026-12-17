from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        course_taken = set()
        d = defaultdict(list)
        for c, p in prerequisites:
            d[c].append(p)
        visited = set()
        def dfs(c):
            if c not in d:
                course_taken.add(c)
                return True
            if c in course_taken:
                return True
            if c in visited:
                return False
            visited.add(c)
            for p in d[c]:
                if not dfs(p):
                    return False
            course_taken.add(c)
            visited.remove(c)
            return True
        for c in d:
            if not dfs(c):
                return False
        return len(course_taken) <= numCourses



