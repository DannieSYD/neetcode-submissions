class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # ["4", "13", "5", "/", "+"] means (4 + (13 / 5)）
        # stack, first in last out
        # pop()
        def dfs():
            c = tokens.pop()
            if c not in "+-*/":
                return int(c)
            
            right = dfs()
            left = dfs()

            if c == "+":
                return right + left
            elif c == '-':
                return left - right
            elif c == '*':
                return left * right
            elif c == '/':
                return int(left / right)
            
        return dfs()
        
