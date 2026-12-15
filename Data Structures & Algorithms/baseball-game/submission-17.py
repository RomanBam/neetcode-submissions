class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in operations:
            if i == '+':
                record.append(record[-1] + record[-2])
            elif i == 'D':
                double = record[-1]
                doublesum = double * 2
                record.append(doublesum)
            elif i == 'C':
                record.pop()
            else:
                record.append(int(i))
        return sum(record)
