import math 

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        tokenstack = []
        for char in tokens:                
            if char == "+":
                operand1 = int(tokenstack.pop())
                operand2 = int(tokenstack.pop())
                tokenstack.append(operand2 + operand1)
            elif char == "-":
                operand1 = int(tokenstack.pop())
                operand2 = int(tokenstack.pop())
                tokenstack.append(operand2 - operand1)
            elif char == "*":
                operand1 = int(tokenstack.pop())
                operand2 = int(tokenstack.pop())
                tokenstack.append(operand2 * operand1)
            elif char == "/":
                operand1 = int(tokenstack.pop())
                operand2 = int(tokenstack.pop())
                tokenstack.append(int(operand2 / operand1))
            else:
                tokenstack.append(int(char))
        return tokenstack[0]
        