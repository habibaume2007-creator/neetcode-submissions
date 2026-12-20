# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        a = deque()
        if root:
            a.append(root)

        level = 0
        while a:
            for i in range(len(a)):
                node = a.popleft()
                if node.left:
                    a.append(node.left)
                if node.right:
                    a.append(node.right)
            level += 1
        return level
