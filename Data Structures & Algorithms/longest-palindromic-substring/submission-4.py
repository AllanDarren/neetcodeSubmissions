class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        for i in range(len(s)):
            l = r = i
            #odd
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            
            if r - l - 1 > len(res):
                res = s[l + 1: r]
                   
            l, r = i - 1, i
            acc = ""
            #even
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            
            if r - l - 1 > len(res):
                res = s[l + 1: r]

        return res
            


