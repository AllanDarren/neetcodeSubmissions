class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # dfs on the start of the letter
            #I want to have a pointer i that track the start of the letter
        rows = len(board)
        cols = len(board[0])
        
        #
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        def dfs(r, c, i):
            if i == len(word):
                return True
            
            if (r < 0 or c < 0 or r >= rows or c >= cols or (r, c) in path or word[i] != board[r][c]):
                return False
            
            path.add((r, c))
            res = False
            for dire in directions:
                rd, cd = r + dire[0], c + dire[1]
                res = res or dfs(rd, cd, i + 1)

            path.remove((r, c))
            return res

        path = set()
        i = 0
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True
        return False
            
        