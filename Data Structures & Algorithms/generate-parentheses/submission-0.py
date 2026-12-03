class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # I can't start with a closing bracket
        # I can't close more than I oppened
        res = []
        def backtrack(op, cl, acc):
            if cl > op or cl > n or op > n:
                return

            if op == n and cl == n:
                return res.append(acc)
            
            
            acc += "("
            backtrack(op + 1, cl, acc)
            acc = acc[:-1]
            acc += ")"
            backtrack(op, cl + 1, acc)
            acc = acc[:-1]
        
        backtrack(0, 0, "")
        return res
            

        