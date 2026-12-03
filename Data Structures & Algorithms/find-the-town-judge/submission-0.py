class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        #[[1,3],[4,3],[2,3]]
        #[0, 0, 3, 0] n = 4
        setTrust = set(p[0] for p in trust)

        bucket = [0] * n
        for p1, p2 in trust:
            bucket[p2 - 1] += 1

        for i, tc in enumerate(bucket):
            if tc == n - 1 and i + 1 not in setTrust:
                return i + 1
        return -1