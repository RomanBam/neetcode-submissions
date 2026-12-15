class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = []
        for op in tokens:
            if op == '+':
                result.append(result.pop() + result.pop())
            elif op == '*':
                result.append(result.pop() * result.pop())
            elif op == '-':
                a, b = result.pop() , result.pop()
                result.append(b - a)
            elif op == '/':
                a, b = result.pop() , result.pop()
                result.append(int(float(b / a )))
            else:
                result.append(int(op))
        return result[0]