"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        #creating copy nodes between nodes insted of using hashmap
        temp=head
        while temp:
            newnode=Node(temp.val)
            newnode.next=temp.next
            temp.next=newnode
            temp=newnode.next
        
        #setting random pointers
        temp=head
        while temp:
            if temp.random:
                temp.next.random=temp.random.next
            temp=temp.next.next
        #dealing with next pointers 
        dummy=Node(-1)
        res=dummy
        temp=head
        while temp:
            res.next=temp.next
            temp.next=temp.next.next
            res=res.next
            temp=temp.next
            
        return dummy.next
