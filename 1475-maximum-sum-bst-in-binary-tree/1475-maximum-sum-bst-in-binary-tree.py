# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: Optional[TreeNode]) -> int:
        self.maxsum=0

        def postorder(root):
            if not root:
                #(isBST,sum,lmin/rmin,lmax/rmax)
                return (True,0,float('inf'),float('-inf'))
            isBST_left,suml,lmin,lmax=postorder(root.left)
            isBST_right,sumr,rmin,rmax=postorder(root.right)

            if isBST_left and isBST_right and lmax<root.val<rmin:
                cursum=root.val+suml+sumr
                self.maxsum=max(cursum,self.maxsum)
                return (True,cursum,min(root.val,lmin),max(root.val,rmax))
            else:
                return (False,0,0,0)
            


        postorder(root)
        return self.maxsum