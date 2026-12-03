class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [(temperatures[0], 0)]

        for i in range(len(temperatures)):
            while stack:
                topValue = stack[-1][0]
                topIndice = stack[-1][1]
                if temperatures[i] > topValue:
                    res[topIndice] = i - topIndice
                    stack.pop()
                else:
                    stack.append((temperatures[i], i))
                    break
            stack.append((temperatures[i], i))
        return res
            

        