class Solution:
    def isValid(self, s: str) -> bool:
        match = {")" : "(", "]" : "[", "}" : "{"}
        stack = []

        for br in s:

            if br not in match:
                stack.append(br)
            
            else:
                if len(stack) == 0 or match[br] != stack[-1]:
                    return False
                
                stack.pop()

            
        if len(stack) == 0:
            return True
        
        return False
        