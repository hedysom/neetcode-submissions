class Solution:
    def isValid(self, s: str) -> bool:
        
        def isCorresponding(s: str, t: str) -> bool:
            if s == '(' and t == ')':
                return True
            if s == '[' and t == ']':
                return True
            if s == '{' and t == '}':
                return True
            return False

        def isLeft(s: str) -> bool:
            if s == '(' or s == '[' or s == '{':
                return True
            return False

        def isRight(s: str) -> bool:
            if s == ')' or s == '}' or s == ']':
                return True
            return False

        stack = []
        for c in s:
            if isLeft(c):
                stack.append(c)
            if isRight(c):
                if len(stack) == 0:
                    return False
                t = stack.pop()
                if not isCorresponding(t,c):
                   return False 
        if len(stack) == 0:
            return True
        return False