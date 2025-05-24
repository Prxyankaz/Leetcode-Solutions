# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right



class Solution(object):
    
    def height(self,root):
        if root is None:
            return 0
        left=self.height(root.left)
        right=self.height(root.right)
        self.max_diameter = max(self.max_diameter, left + right)
        return 1+max(left,right)
    def diameterOfBinaryTree(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        self.max_diameter = 0
        self.height(root)
        return self.max_diameter