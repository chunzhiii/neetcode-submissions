import heapq
from collections import deque, defaultdict
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d = defaultdict(int)
        for task in tasks:
            d[task] += 1
        heap = list(d.values())
        heapq.heapify_max(heap)
        q = deque()
        t = 0
        while heap or q:
            if q and q[0][1] <= t:
                new_task = q.popleft()
                heapq.heappush_max(heap, new_task[0])
            if heap:
                task = heapq.heappop_max(heap) - 1
                if task > 0:
                    q.append((task, t + n + 1))
            t += 1
        return t
