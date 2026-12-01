class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.ans = 0
        def depth(node):
            if not node: return 0
            L, R = depth(node.left), depth(node.right)
            self.ans = max(self.ans, L + R)
            return 1 + max(L, R)
        depth(root)
        return self.ans