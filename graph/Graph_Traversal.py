from collections import deque

# DFS: Uses a list as a Stack (LIFO)
def dfs(graph, start):
    visited = set([start])
    stack = [start]
    
    while stack:
        node = stack.pop()  # Removes the MOST RECENT node
        print(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

# BFS: Uses a deque as a Queue (FIFO)
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    
    while queue:
        node = queue.popleft()  # Removes the OLDEST node
        print(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

'''
• Base Cases (Boundary & State Checks): 
    Before processing a cell, verify that r and c are within the grid bounds (0 <= r < rows and 0 <= c < cols), 
    the cell hasn't been visited yet, and it meets any problem-specific condition (e.g., not a wall/obstacle).
• Visited Tracking: 
    Use a visited set (or 2D boolean matrix) so you don't visit the same cell twice and get stuck in an infinite loop. 
    (Tip: If allowed by the problem, you can also mutate the grid in-place—such as changing "1" to "0"—to save memory).
• Direction Vectors: 
    Loop through a list of coordinate offsets [(-1, 0), (1, 0), (0, -1), (0, 1)] to cleanly explore all 4 neighbors.
    For 8-directional movement (including diagonals), add (-1, -1), (-1, 1), (1, -1), (1, 1).

'''
def dfs_grid_recursive(grid):
  if not grid or not grid[0]:
    return

  rows, cols = len(grid), len(grid[0])
  visited = set()
  directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right

  def dfs(r, c):
    # 1. Check bounds, visited status, and valid cell condition
    if (
        r < 0
        or r >= rows
        or c < 0
        or c >= cols
        or (r, c) in visited
        or grid[r][c] == 0  # Example: 0 represents a wall/water
    ):
      return

    # 2. Mark as visited and process the cell
    visited.add((r, c))
    print(f"Visiting: ({r}, {c}) -> {grid[r][c]}")

    # 3. Explore all valid neighbors
    for dr, dc in directions:
      dfs(r + dr, c + dc)

  # Start traversal from (0, 0) or loop through all cells for disconnected components
  for r in range(rows):
    for c in range(cols):
      if (r, c) not in visited and grid[r][c] != 0:
        dfs(r, c)