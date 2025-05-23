from collections import deque

class Solution(object):
    def widthOfBinaryTree(self, root):
        if not root:
            return 0

        max_width = 0
        q = deque([(root, 0)])  # Store (node, index)

        while q:
            level_length = len(q)
            _, level_head_index = q[0]  # First index in the level

            for _ in range(level_length):
                node, index = q.popleft()
                # Normalize index to avoid overflow
                index -= level_head_index

                if node.left:
                    q.append((node.left, 2 * index))
                if node.right:
                    q.append((node.right, 2 * index + 1))

          
            current_width = index + 1  # Because index was last node's normalized index
            max_width = max(max_width, current_width)

        return max_width
