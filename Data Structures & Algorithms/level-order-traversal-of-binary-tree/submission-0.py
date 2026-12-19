# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res=[]
        if root is None:
            return res
        queue = deque()
        queue.append(root)
        while queue:
            level_size=len(queue)
            current_level=[]
            # Process all nodes of the current level
            for i in range(level_size):

                # Remove the front node from the queue
                node = queue.popleft()

                # Add the current node's value to the level
                current_level.append(node.val)

                # If left child exists, add it to the queue
                if node.left:
                    queue.append(node.left)

                # If right child exists, add it to the queue
                if node.right:
                    queue.append(node.right)

            # Add the completed level to the final result
            res.append(current_level)

        # Return the level order traversal
        return res

