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
        if not x and not y:
            return True
        if not x or not y:
            return False
        

        
        return x.val==y.val and self.symmetric(x.left,y.right) and self.symmetric(x.right,y.left) 