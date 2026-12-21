class Solution:
    def tribonacci(self, n: int) -> int:
        if n ==0:
            return 0
        
        if n == 1:
            return 1
        
        if n == 2:
            return 1
            
        sequence = [0, 1, 1]
        it = n - (len(sequence) - 1)
        
        for i in range(it):
            res = 0
            for j in range(-1, -4, -1):
                res += sequence[j]
            sequence.append(res)

        return sequence[-1]







        

        

        