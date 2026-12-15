class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in operations:
            if i == '+':
                prevsum = (record[-1] + record[-2])
                record.append(prevsum)
            elif i == 'D':
                double = record[-1]
                doublesum = double * 2
                record.append(doublesum)
            elif i == 'C':
                record.pop()
            else:
                record.append(int(i))
        res = 0
        for num in record:
            if num != '+' or 'D' or 'C':
                res += num
        return num
