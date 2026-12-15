class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = [0]
        for i in operations:
            if i == int:
                record.stack.append[i]
            if i == "+":
                num1 = record.stack.pop()
                num2 = record.stack.pop()
                num1 + num2 == prevsum
                record.stack.append(prevsum)
            if i == "D":
                double = record.stack.pop()
                doublesum = double * 2
                record.stack.append(doublesum)
            if i == "C":
                record.stack.pop()
        return record


