class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        first = second = prev = None
        
        def inorder(node):
            nonlocal first, second, prev
            if not node:
                return
            
            inorder(node.left)
            
            # Cek pelanggaran BST
            if prev and prev.val > node.val:
                if not first:
                    first = prev  # pelanggaran pertama
                second = node   # pelanggaran terakhir
                
            prev = node
            inorder(node.right)
        
        inorder(root)
        
        # Tukar nilai dua node yang tertukar
        if first and second:
            first.val, second.val = second.val, first.val
