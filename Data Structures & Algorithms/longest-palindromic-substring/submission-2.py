class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        max_count = 0
        res = ''
        for i in range(n):
            c = 1
            l, r = i - 1, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                c += 2
                l -= 1
                r += 1
            if c > max_count:
                res = s[l+1 :r]
                max_count = c
            
        
        for i in range(n):
            l, r = i, i + 1
            c = 0
            while l >= 0 and r < n and s[l] == s[r]:
                c += 2
                l -= 1
                r += 1
            if c > max_count:
                res = s[l+1:r]
                max_count = c
        
        return res