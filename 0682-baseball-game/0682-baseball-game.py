class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record = [] 
        for ops in operations: 
            if ops == '+': 
                record.append(int(record[-1])+int(record[-2]))
            elif ops == 'C': 
                record.remove(record[-1])
            elif ops == 'D': 
                record.append(2*int(record[-1]))
            else: 
                record.append(int(ops))
        print(record)
        return sum(record)