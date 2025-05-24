# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution(object):
    def findpath(self,root,p,path):
        if not root:
            return False
        path.append(root)
        if root.val==p.val:
            return True
        if self.findpath(root.left,p,path):
            return True
        if self.findpath(root.right,p,path):
            return True
        path.pop()
        return False
        
        




    def lowestCommonAncestor(self, root, p, q):
        """
        :type root: TreeNode
        :type p: TreeNode
        :type q: TreeNode
        :rtype: TreeNode
        """
        p1=[]
        self.findpath(root,p,p1)
        p2=[]
        self.findpath(root,q,p2)

        
        i = 0
        while i < len(p1) and i < len(p2) and p1[i] == p2[i]:
            i += 1

        return p1[i - 1]