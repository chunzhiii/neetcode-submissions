class Solution:
    def countSubstrings(self, s: str) -> int:
        self.count = 0
        n = len(s)
        def count(i):
            self.count += 1
            l, r = i - 1, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                self.count += 1
                l -= 1
                r += 1
            
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                self.count += 1
                l -= 1
                r += 1
        
        for i in range(n):
            count(i)
        return self.count
            