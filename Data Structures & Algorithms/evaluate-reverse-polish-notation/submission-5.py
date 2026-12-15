class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = []
        for op in tokens:
            if op == '+':
                result.append(tokens[-1] + tokens[-2])
            if op == '*':
                result.append(int(tokens[-1]) * result)
            if op == '-':
                result.append(int(tokens[-1]) - result)
            if op == '/':
                result.append(int(tokens[-1]) // result)
        return result

