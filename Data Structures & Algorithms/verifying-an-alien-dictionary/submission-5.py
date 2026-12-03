class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        orderToNum = {n:i for i, n in enumerate(order)}
        #[hello, he]

        for i in range(len(words) - 1):
            
            for j in range(len(words[i])):
                if j == len(words[i + 1]) or orderToNum[words[i][j]] > orderToNum[words[i + 1][j]]:

                    return False
                
                if j < len(words[i + 1]) and orderToNum[words[i][j]] < orderToNum[words[i + 1][j]]:
                    break
        return True