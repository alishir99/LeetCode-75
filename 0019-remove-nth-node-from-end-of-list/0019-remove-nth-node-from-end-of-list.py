# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        slow = fast = head  
        l = 0
        while fast: 
            fast = fast.next 
            l +=1
        if n ==l: return head.next
        for i in range(l-n-1): 
            slow = slow.next
        slow.next = slow.next.next  
        return head