class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record = [] 
        for ops in operations: 
            if ops == '+': 
                record.append(int(record[-1])+int(record[-2]))
            elif ops == 'C': 
                record.pop()
            elif ops == 'D': 
                record.append(2*int(record[-1]))
            else: 
                record.append(int(ops))
        return sum(record)