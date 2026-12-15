class MinStack:

    def __init__(self):
        self.stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)

    def pop(self) -> None:
        self.stack.pop()

    def top(self) -> int:
        return self[-1]

    def getMin(self) -> int:
        tmp = []
        mini = self[-1]

        while len(self):
            mini = min(mini, self[-1])
            tmp.append(self.pop())
        while len(tmp):
            self.append(tmp.pop())
        return mini
