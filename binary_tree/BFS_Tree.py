'''

Level-Order
	BFS	Level 0 → Level 1 → Level 2 (left to right)


BFS Variations That Do Exist

While BFS doesn't use pre/in/post-order, you can adjust the direction within each level:
• Zigzag (Spiral) Level-Order: Alternates left-to-right and right-to-left on each depth level.
• Reverse Level-Order: Collects levels from bottom to top (usually by reversing the final list or using a stack).
• Right-Side / Left-Side View: Captures only the last or first node processed in each level loop.

'''

def bfs_flat(root: Optional[TreeNode]) -> list[int]:
    if not root:
        return []

    queue: deque[TreeNode] = deque([root])
    order: list[int] = []

    while queue:
        node = queue.popleft()
        order.append(node.val)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return order

def bfs_by_level(root: Optional[TreeNode]) -> list[list[int]]:
    if not root:
        return []

    queue: deque[TreeNode] = deque([root])
    levels: list[list[int]] = []

    while queue:
        level_size = len(queue)
        current_level: list[int] = []

        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        levels.append(current_level)

    return levels