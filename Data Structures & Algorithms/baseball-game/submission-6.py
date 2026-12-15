class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = [0]
        for i in operations:
            if i == int:
                record.append(i)
            elif i == '+':
                num1 = record.pop()
                num2 = record.pop()
                num1 + num2 == prevsum
                record.append(prevsum)
            elif i == 'D':
                double = record.pop()
                doublesum = double * 2
                record.append(doublesum)
            elif i == 'C':
                record.pop()
        for num in record:
            num += num
        return num


