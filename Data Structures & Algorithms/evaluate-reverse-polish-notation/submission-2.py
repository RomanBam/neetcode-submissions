class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = []
        currentsum = []
        for op in tokens:
            if op == '+':
                result.append(tokens[-1] + tokens[-2])
                result = currentsum
            if op == '*':
                result.append(tokens[-1] * currentsum)
            if op == '-':
                result.append(tokens[-1] - currentsum)
            if op == '/':
                result.append(tokens[-1] // currentsum)
        return currentsum

