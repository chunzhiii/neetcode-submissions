from collections import defaultdict, deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        d = defaultdict(list)
        length = len(beginWord)
        visited = set()
        for w in wordList:
            for i in range(length):
                pat = w[:i] + '*' + w[i+1:]
                d[pat].append(w)
        q = deque()
        q.append(beginWord)
        count = 1
        while q:
            for _ in range(len(q)):
                cur = q.popleft()
                visited.add(cur)
                if cur == endWord:
                    return count
                for i in range(length):
                    pat = cur[:i] + '*' +cur[i+1:]
                    for c in d[pat]:
                        if c not in visited:
                            q.append(c)
            count += 1
        return 0