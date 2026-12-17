'''

Summary of the Three DFS Orders
Post-Order (Bottom-Up)
	Left → Right → Node     Aggregating subtree results; deleting trees
    
The Bottom-Up DFS approach is a post-order traversal pattern where recursive calls go deep to the leaves or base cases first,
 and each node computes its result using values returned from its children before passing a value back up to its parent.

How It Works

• Recurse first: Call DFS on child nodes (or subproblems) before processing the current node.
• Aggregate child results: Combine return values from subtrees (such as left and right child outputs) at the current node.
• Return upward: Pass the computed result back to the caller so ancestor nodes can build on it.

When to Use It

• Subtree-dependent answers: Best when a node's result depends on whole subtrees rather than a path from the root, such as tree height, diameter, or subtree sums.
• Structural checks: Useful for validating properties across subtrees (such as balance or symmetry) where child states must be resolved first.

Pre-Order (Top-Down)
	Node → Left → Right	    Passing state/constraints down;  copying trees
The Top-Down DFS approach is a pre-order traversal pattern where each node processes its own data and passes accumulated state 
or constraints down to its children as function parameters before recursing deeper.

How It Works

• Process first: Update state or evaluate conditions at the current node upon arrival.
• Pass downward: Pass updated values (like current depth, path sum, or valid min/max bounds) as arguments into recursive calls for child nodes.
• Finalize at leaves: Often records answers in a global/nonlocal variable or returns a boolean when reaching a leaf or base case, rather than combining child return values.

When to Use It

• Path-dependent problems: Ideal when the answer depends on the path taken from the root to a node, such as root-to-leaf path sums, path tracking, or depth calculation.
• Constraint propagation: Useful when parent nodes impose rules on descendants, such as validating a Binary Search Tree (passing min_val and max_val bounds downward).


In-Order
	Left → Node → Right	    Retrieving sorted order or validating BSTs
The In-Order DFS approach is a traversal pattern specifically for binary trees where the algorithm visits the left subtree, 
processes the current node, and then visits the right subtree (Left → Node → Right).

How It Works

• Explore left: Recurse all the way down the left child branch first.
• Process current: Perform work on the current node once its left subtree is completely handled.
• Explore right: Recurse into the right child branch afterward.

When to Use It

• Binary Search Trees (BSTs): Essential for BST problems because in-order traversal visits nodes in strictly ascending sorted order.
• Rank and validation: Ideal for finding the k-th smallest element, validating if a tree is a valid BST by tracking the previous node's value, or flattening a BST into a sorted list.

'''

def dfs_tree(root: TreeNode | None) -> list[int]:
    if not root:
        return []

    stack = [root]
    order = []

    while stack:
        node = stack.pop()
        order.append(node.val)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return order

def dfs_tree(root: TreeNode | None) -> list[int]:
    order = []

    def traverse(node: TreeNode | None) -> None:
        if not node:
            return

        order.append(node.val)   # Preorder: process before children
        traverse(node.left)
        # order.append(node.val) # Inorder: process between children
        traverse(node.right)
        # order.append(node.val) # Postorder: process after children

    traverse(root)
    return order