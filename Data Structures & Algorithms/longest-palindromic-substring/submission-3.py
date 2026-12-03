class Solution:
    def longestPalindrome(self, s: str) -> str:
        "sabba"
        "adf"
        "ddsaba"
        res = ""
        for i in range(len(s)):
            l = r = i
            acc = ""
            #odd
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if l == r:
                    acc += s[l]
                else:
                    acc = s[l] + acc + s[r]
                l -= 1
                r += 1
            
            if len(acc) > len(res):
                res = acc
                   
            l, r = i - 1, i
            acc = ""
            #even
            while l >= 0 and r < len(s) and s[l] == s[r]:
                acc = s[l] + acc + s[r]
                l -= 1
                r += 1
            
            if len(acc) > len(res):
                res = acc

        return res
            


