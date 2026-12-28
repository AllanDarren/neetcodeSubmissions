class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = 0
        
        def palindrome(l, r):
            nonlocal res
            nonlocal resLen
            while l >= 0 and r <= len(s) - 1 and s[l] == s[r]:
                if r - l + 1 > resLen:
                    resLen = r - l + 1
                    res = s[l: r + 1]
                l -= 1
                r += 1

        for i in range(len(s)):
            #odd
            l , r = i, i
            palindrome(l, r)
            
            #even
            l , r = i, i + 1
            palindrome(l, r)

        return res