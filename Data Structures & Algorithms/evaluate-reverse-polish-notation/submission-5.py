class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token not in "+-*/":
                stack.append(int(token))
                continue
            
            if token == "+":
                first, second = stack.pop(), stack.pop()
                stack.append(first + second)
            elif token == "-":
                first, second = stack.pop(), stack.pop()
                stack.append(second - first)
            elif token == "*":
                first, second = stack.pop(), stack.pop()
                stack.append(first * second)
            elif token == "/":
                first, second = stack.pop(), stack.pop()
                stack.append(int(float(second / first)))
        
        return stack[0]