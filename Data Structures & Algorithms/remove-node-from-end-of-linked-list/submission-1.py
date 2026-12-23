# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        if n == length:
            return head.next

        pos = length - n - 1

        curr = head 
        p = 0
        while curr:
            if p == pos:
                curr.next = curr.next.next
                break
            p+=1
            curr = curr.next

        return head



        