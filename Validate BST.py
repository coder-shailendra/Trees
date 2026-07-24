class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def check(self, root, minimum, maximum):
        if root is None:
            return True
        if root.val < minimum or root.val > maximum:
            return False
        checkleft = self.check(root.left, minimum, root.val - 1)
        checkright = self.check(root.right, root.val + 1, maximum)
        return checkleft and checkright
    def isValidBST(self, root):
        return self.check(root, -100000000, 100000000)
root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(2)
root.left.right = TreeNode(8)
root.right.left = TreeNode(12)
root.right.right = TreeNode(20)
obj = Solution()
print(obj.isValidBST(root))