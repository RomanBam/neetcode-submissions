class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = []
        currentsum = []
        for op in tokens:
            if op == '+':
                result.append(token[-1] + token[-2])
                result = currentsum
            if op == '*':
                result.append(token[-1] * currentsum)
            if op == '-':
                result.append(token[-1] - currentsum)
            if op == '/':
                result.append(token[-1] // currentsum)
        return currentsum

