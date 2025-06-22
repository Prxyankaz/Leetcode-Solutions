# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        q=deque([(root,0)])
        maxWidth=0
        while q:

            level_Len=len(q)
            _,minlen_ofLevel=q[0]
            for i in range(level_Len):
                node,index=q.popleft()
                index-=minlen_ofLevel
                if node.left:
                    q.append((node.left, 2 * index))
                if node.right:
                    q.append((node.right, 2 * index + 1))
            maxWidth=max(maxWidth,index+1)
        return maxWidth