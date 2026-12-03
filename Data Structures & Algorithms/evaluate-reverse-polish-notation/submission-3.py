class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for t in tokens:
            if t == '+':
                res = stack.pop() + stack.pop()
                stack.append(res)
                
            elif t == '-':
                a, b = stack.pop(), stack.pop()
                res = b - a
                stack.append(res)
                
            elif t == '*':
                res = stack.pop() * stack.pop()
                stack.append(res)
            elif t == "/":
                a, b = stack.pop(), stack.pop()
                res = int(b / a)
                stack.append(res)
            else:
                stack.append(int(t))

        return stack[-1]
        