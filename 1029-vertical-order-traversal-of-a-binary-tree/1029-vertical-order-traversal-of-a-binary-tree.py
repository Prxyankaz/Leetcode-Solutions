# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        q=deque([(root,0,0)])
        result=[]
        while q:
            node,col,row=q.popleft()
            result.append((col,row,node.val))
            if node.left:
                q.append((node.left,col-1,row+1))
            if node.right:
                q.append((node.right,col+1,row+1))
        result.sort()  
        res = defaultdict(list)
        for col, row, val in result:
            res[col].append(val)
        
        return [res[x] for x in sorted(res)]

