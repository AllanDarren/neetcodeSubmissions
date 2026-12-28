class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        def findPalindromes(l, r):
            nonlocal res
            while l >= 0 and r <= len(s) - 1 and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

        for i in range(len(s)):
            #odd
            l , r = i, i
            findPalindromes(l, r)

            l, r = i, i + 1
            findPalindromes(l, r)

        return res
        