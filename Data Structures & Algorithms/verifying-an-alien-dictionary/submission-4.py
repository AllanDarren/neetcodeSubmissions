class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        orderMap = {}
        #["aa", "a", dag"]
        for i, l in enumerate(order):
            orderMap[l] = i
        
        i, j = 0, 0
        while i < len(words) - 1:
            curr = words[i]
            nextt = words[i + 1]

            while  j < len(curr) and j < len(nextt) and curr[j] == nextt[j]:
                j += 1

            if (j == len(nextt) and j < len(curr)) or (j < len(nextt) and j < len(curr)) and orderMap[curr[j]] > orderMap[nextt[j]]:
                return False
            i += 1
            j = 0

        return True
        
