# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSymmetric(self, root):
        if not root:
            return True
        

        else:
            return self.symmetric(root.left,root.right)
    def symmetric(self,x,y):
        if x==None and y==None:
            return True
        elif x!=None and y!=None and x.val==y.val:
            return self.symmetric(x.left,y.right) and self.symmetric(x.right,y.left)
        """
        :type root: TreeNode
        :rtype: bool
        """
        