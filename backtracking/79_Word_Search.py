'''
https://leetcode.com/problems/combination-sum/description/
'''
'''
Intuition
We want to check if the word can be formed by moving up/down/left/right in the grid, using each cell at most once in a single path.

Instead of keeping a separate visited matrix (extra space), we temporarily mark the current cell as used by replacing its character with a special value (like '#').
This means:

    If we ever see '#', we know this cell is already in our current path → we can't reuse it.
After exploring from that cell, we restore the original character (this is the "backtrack" step), so other paths can use it.
So the idea is:
    Try every cell as a starting point.
    Do DFS to match the word character by character.
    Mark → explore neighbors → unmark.

Algorithm

1 Let ROWS, COLS be grid size.
2 Define dfs(r, c, i) meaning: "Can we match word[i...] starting from cell (r, c)?"
3 Base case: if i == len(word), we matched all characters → return true.
4 Fail cases: if out of bounds, current cell doesn't match word[i], or cell is already used ('#') → return false.
5 Mark the cell as used (set it to '#').
6 Try DFS in 4 directions with i + 1.
7 Restore the cell back to its original character (backtrack).
8 Run dfs(r, c, 0) from every cell (r, c). If any returns true, answer is true; otherwise false.

'''
class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        if not board or not board[0]:
            return False

        ROWS, COLS = len(board), len(board[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # Up, Down, Left, Right

        def dfs(r, c, i):
            # 0. Success base case: matched all characters in word
            if i == len(word):
                return True

            # 1. Check bounds, visited status ('#'), and valid cell condition
            if (
                r < 0
                or r >= ROWS
                or c < 0
                or c >= COLS
                or board[r][c] == "#"
                or word[i] != board[r][c]
            ):
                return False

            # 2. Mark as visited in-place for the current path
            board[r][c] = "#"

            # 3. Explore all valid neighbors
            res = False
            for dr, dc in directions:
                if dfs(r + dr, c + dc, i + 1):
                    res = True
                    break

            # 4. Backtrack: unmark cell so other paths can reuse it
            board[r][c] = word[i]
            return res

        # 5. Start traversal from every cell on the board
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True

        return False

grid = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
]
word = "ABCCED"
result = Solution.exist(None, grid, word)
print(result)
for row in grid:
    print(*row)