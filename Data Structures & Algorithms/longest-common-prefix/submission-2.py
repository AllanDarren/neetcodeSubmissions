class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for k, c in enumerate(strs[0]):
            for s in strs[1:]:
                if k == len(s) or s[k] != c:
                    return strs[0][:k]
        return strs[0]
        
                


        
        

        