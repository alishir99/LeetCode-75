# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0,head) 
        old = dummy 
        for _ in range(left-1): 
            old = old.next 
        left_node = old 

        for _ in range(right-left+1): 
            old = old.next 
        right_node = old 
       
        prev, curr = None, left_node.next
        while prev != right_node: 
            nxt = curr.next 
            curr.next = prev
            prev = curr
            curr = nxt
     
        
        left_node.next.next = curr
        left_node.next = prev
        return dummy.next 