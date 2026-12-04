class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        visit = set(deadends)
        q = deque([["0000", 0]])

        def createChilds(curr):
            for i in range(4):
                s1 = curr[0]
                s1 = s1[:i] + str((int(curr[0][i]) + 1)%10) + s1[i + 1 :]
                q.append([s1, curr[1] + 1])
                s2 = curr[0]
                s2= s2[:i] + str((int(curr[0][i]) - 1 + 10)%10) + s2[i + 1 :]
                q.append([s2, curr[1] + 1])

        while q:
            curr = q.popleft()
            if curr[0] == target:
                return curr[1]

            if curr[0] not in visit:
                for i in range(4):
                    createChilds(curr)
            visit.add(curr[0])
        return -1



