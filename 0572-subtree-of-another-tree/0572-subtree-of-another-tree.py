class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        def same(p, q):
            if not p or not q:
                return p is q
            return p.val == q.val and same(p.left, q.left) and same(p.right, q.right)

        if not root:
            return False
        return same(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)