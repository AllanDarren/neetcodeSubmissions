class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digitToLetter = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }
        
        comb = []
        res = []

        if not digits:
            return []

        def dfs(i):
            if i >= len(digits):
                res.append("".join(comb))
                return
            
            for d in digitToLetter[digits[i]]:
                comb.append(d)
                dfs(i + 1)
                comb.pop()

        dfs(0)
        return res

