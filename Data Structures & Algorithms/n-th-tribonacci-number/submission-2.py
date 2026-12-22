class Solution:
    def tribonacci(self, n: int) -> int:
        sequence = [0, 1, 1]
        if n < len(sequence):
            return sequence[n]
        
        for i in range(3, n + 1):
            fn = sum(sequence)
            sequence[0] = sequence[1]
            sequence[1] = sequence[2]
            sequence[2] = fn
        print(sequence)
        return sequence[-1]

        