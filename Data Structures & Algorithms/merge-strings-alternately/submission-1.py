class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # O(n) n being the length of the smallest word
        res = ""
        if len(word1) >= len(word2):
            for i in range(len(word1)):
                res += word1[i]
                res += word2[i] if i <= len(word2) - 1 else ""
        else:
            for i in range(len(word2)):
                res += word1[i] if i <= len(word1) - 1 else ""
                res += word2[i] 
        
        return res