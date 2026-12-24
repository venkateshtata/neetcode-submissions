# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy               # the node just before the group

        while True:
            # Step 1: find the last node of this group
            kth = self.getKth(group_prev, k)
            if not kth:
                break                    # fewer than k nodes left
            group_next = kth.next        # the node just after the group

            # Step 2: reverse the group
            prev = group_next
            curr = group_prev.next
            while curr != group_next:
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node

            # Step 3: reconnect and move to the next group
            old_first = group_prev.next  # now the last node of the group
            group_prev.next = kth        # kth is now the first node
            group_prev = old_first

        return dummy.next

    # Return the node k steps after curr, or None
    def getKth(self, curr, k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr