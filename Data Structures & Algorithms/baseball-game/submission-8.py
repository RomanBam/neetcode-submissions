class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = [0]
        for i in operations:
            if i == int:
                record.append(i)
            elif i == '+':
                prevsum = record[-1] + record[-2]
                record.append(prevsum)
            elif i == 'D':
                double = record[-1]
                doublesum = double * 2
                record.append(doublesum)
            elif i == 'C':
                record.pop()
        for num in record:
            num += num
        return num


