class Solution:
    def numDecodings(self, s: str) -> int:
        mem = {}
        def dfs(i):
            if i in mem:
                return mem[i]

            if i == len(s) - 1 and s[i] != "0":
                return 1
            
            if i > len(s) - 1:
                return 1
            
            if s[i] == "0":
                return 0

            mem[i] = dfs(i + 1)
            mem[i] += dfs(i + 2) if int(s[i: i + 2]) <= 26 else 0

            return mem[i]

        return dfs(0)