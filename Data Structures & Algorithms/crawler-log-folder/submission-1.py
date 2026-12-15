class Solution:
    def minOperations(self, logs: List[str]) -> int:
        res = []
        for log in logs:
            if log == '../':
                res.pop()
            elif log != './':
                res.append(log)
        return len(res)