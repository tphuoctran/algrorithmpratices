'''
Given the root of a binary tree, return its maximum depth.

A binary tree's maximum depth is the number of nodes along the longest path from the root node down to the farthest leaf node.

Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: 3

Example 2:
Input: root = [1,null,2]
Output: 2

Constraints:

The number of nodes in the tree is in the range [0, 104].
-100 <= Node.val <= 100
'''
'''
Approach
maximum depth -> DFS

Feature	                Top-Down DFS	                    Bottom-Up DFS
Traversal Order
	                    Pre-order (process before recursing)	Post-order (recurse before processing)
Data Flow
	                    Parent → Child (via parameters) 	Child → Parent (via return values)
Best For
	                    Root-to-leaf paths, passing constraints	    Subtree properties (height, balance, LCA)
Complexity
	                    O(N) time, O(H) stack space	    O(N) time, O(H) stack space

    
can be done in both stack or recursive

'''
from helper_modules.TreeNode import TreeNode
from helper_modules.Helper_Binary_Tree import build_binary_tree, print_binary_tree_visually, binary_tree_to_list

def maxDepth_Bottom_Up_DFS(self, root: TreeNode | None) -> int:
    if root is None:
        return 0
    #Recursive Left
    left_depth = self.maxDepth_Bottom_Up_DFS(root.left)
    #Recursive Right
    right_depth = self.maxDepth_Bottom_Up_DFS(root.right)
    
    # Process current node and update global state  or check conditon
    return 1 + max(left_depth, right_depth)

def maxDepth_Top_Down_DFS(self, root: TreeNode | None) -> int:
    ans = 0

    def dfs(node, depth: int) -> None:
        nonlocal ans
        if node is None:
            return
        
        # Process current node and update global state
        if node.left is None and node.right is None:
            ans = max(ans, depth)
        
        # Pass updated state down to children
        #Recursive Left
        dfs(node.left, depth + 1)
        #Recursive Right
        dfs(node.right, depth + 1)

    dfs(root, 1)

    return ans

def maxDepth(self, root: TreeNode | None) -> int:
    if root is None:
        return 0
    
    stack = []
    max_depth = 1

    #tuple store node, and its level
    #node[0] = node, node[1] = its level
    stack.append((root, 1))

    while stack:

        node = stack.pop()
        level = node[1]
        max_depth = max(max_depth, level)

        if node[0].right is not None:
            stack.append((node[0].right, level + 1))

        if node[0].left is not None:
            stack.append((node[0].left, level + 1))

    return max_depth

input_arr = [3,9,20,None,None,15,7]
root = build_binary_tree(input_arr)

print("\n--- Input Array ---")
print(binary_tree_to_list(root))

print("--- Input Visual Structure ---")
print_binary_tree_visually(root)

print(maxDepth(None, root))