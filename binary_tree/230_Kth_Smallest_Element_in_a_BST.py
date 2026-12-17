'''
Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) of all the values of the nodes in the tree.

 
Example 1:
Input: root = [3,1,4,null,2], k = 1
Output: 1
Example 2:


Input: root = [5,3,6,2,4,null,null,1], k = 3
Output: 3
 

Constraints:

The number of nodes in the tree is n.
1 <= k <= n <= 104
0 <= Node.val <= 104
 

Follow up: If the BST is modified often (i.e., we can do insert and delete operations) and you need to find the kth smallest frequently, how would you optimize?
'''
'''
Intuition
    BST, return the kth smallest value -> order of nodes
    -> in-order travel -> travel node from smallest -> highest
    -> save to  an order array
    -> return k element of the array
Algorithm
1. Init order = []
2. DFS in-order to all of node in the tree
3. return order[k] 
'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list

class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        order = []
        def DFS_In_Order(node):
            if not node:
                return
            
            DFS_In_Order(node.left)
            order.append(node.val) # Inorder: process between children
            DFS_In_Order(node.right) 

        #Call DFS_In_Order on input root
        DFS_In_Order(root)

        #the kth smallest value (1-indexed)
        return order[k - 1]

nums = [5,3,6,2,4,None,None,1]
k = 3

root = build_binary_tree(nums)

print(binary_tree_to_list(root))
print_binary_tree_visually(root)

print(Solution.kthSmallest(None,root, k))