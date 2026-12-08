class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i = len(a)-1
        j = len(b)-1
        res =[]
        carry = 0
        while i>=0 or j>=0 or carry: 
            dig1 = int(a[i]) if i>=0 else 0
            dig2 = int(b[j]) if j>=0 else 0
            tot = dig1 + dig2 +carry 
            res.append(str(tot%2))
            carry = tot//2 
            i -=1
            j -=1 
        return ''.join(x for x in res[::-1])

