# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        cur=head
        dummy=ListNode(0)
        dummy.next=head
        cur=dummy
        while cur.next and cur.next.next:
            first=cur.next
            second=cur.next.next
            next_pair=second.next

            cur.next=second
            second.next=first
            first.next=next_pair
        
            cur=first

        return dummy.next