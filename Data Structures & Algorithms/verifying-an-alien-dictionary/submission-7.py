class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        orderToNum = {n:i for i, n in enumerate(order)}
        #[he, hello]

        for i in range(len(words) - 1):
            
            for j in range(len(words[i])):
                print()
                if j == len(words[i + 1]) or orderToNum[words[i][j]] > orderToNum[words[i + 1][j]]:
                    return False
                
                if orderToNum[words[i][j]] == orderToNum[words[i + 1][j]]:
                    continue

                if orderToNum[words[i][j]] < orderToNum[words[i + 1][j]]:
                    break
                
                
        return True