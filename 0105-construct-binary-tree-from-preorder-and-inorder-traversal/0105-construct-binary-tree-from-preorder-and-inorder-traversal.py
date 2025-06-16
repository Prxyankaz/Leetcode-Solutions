# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def build(self,preorder,preStart,preEnd,inorder,inStart,inEnd,mpp):
        if preStart>preEnd or inStart>inEnd:
            return None
        root=TreeNode(preorder[preStart])
        inroot=mpp.get(root.val)
        numsleft=inroot-inStart

        root.left=self.build(preorder,preStart+1,preStart+numsleft,inorder,inStart,inroot-1,mpp)
        root.right=self.build(preorder,preStart+numsleft+1,preEnd,inorder,inroot+1,inEnd,mpp)
        return root
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        #hash values of inorder
        mpp={}
        for i in range(len(inorder)):
            mpp[inorder[i]]=i
        root=self.build(preorder,0,len(preorder)-1,inorder,0,len(inorder)-1,mpp)
        return root

