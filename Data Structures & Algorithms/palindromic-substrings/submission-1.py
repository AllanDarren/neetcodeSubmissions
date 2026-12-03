class Solution:
    res = 0
    def countSubstrings(self, s: str) -> int:
        def checkPalindrome(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                self.res += 1
                l -= 1
                r += 1

        for i in range(len(s)):
            # odd palindrome
            l = r = i
            checkPalindrome(l, r)
            # even palindrome
            l = i - 1
            r = i
            checkPalindrome(l, r)

        return self.res
            

        