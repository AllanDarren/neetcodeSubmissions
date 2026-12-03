class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROW = len(matrix)
        COL = len(matrix[0])
        
        def binarySearch(row):
            l = 0
            r = len(row) - 1
            m = (r + l) // 2

            while r > l:
                print(row[m])
                if row[m] == target:
                    return True
                
                if target > row[m]:
                    l = m + 1
                    m = (r + l) // 2

                else:
                    r = m - 1
                    m = (r + l) // 2

            return row[m] == target
        
        for j in range(ROW - 1):
            if matrix[j][0] == target:
                return True
            
            if target > matrix[j][0] and target < matrix[j + 1][0]:
                return binarySearch(matrix[j])
        
        return binarySearch(matrix[ROW - 1])
        return False