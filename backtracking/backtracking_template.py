'''
Every recursive backtracking problem in a coding interview follows the Choose → Explore → Unchoose pattern. You incrementally build a candidate solution, abandon paths that break the rules, and undo your choice to try the next branch.

Universal Python Backtracking Template

python
def solve_backtracking(candidates):
    result = []

    def backtrack(start_index, path):
        # 1. Base Case: We found a valid complete solution
        if is_goal_reached(path):
            # MUST append a copy (path[:]), not the mutable list reference
            result.append(path[:])
            return

        # 2. Iterate through available choices
        for i in range(start_index, len(candidates)):
            # Optional Pruning: Skip invalid choices or duplicates early
            if not is_valid(candidates[i], path):
                continue

            # 3. Choose: Add candidate to current path
            path.append(candidates[i])

            # 4. Explore: Recurse to build the rest of the path
            # Pass (i + 1) to avoid reusing the same element, or (i) to allow reuse
            backtrack(i + 1, path)

            # 5. Unchoose (Backtrack): Remove candidate to restore state
            path.pop()

    backtrack(0, [])
    return result
Use code with caution.

How to Adapt the Template by Problem Type

Almost all LeetCode backtracking questions are slight tweaks to the base case, the loop starting point, and duplicate handling:

Pattern	                                When to Append	                                        Loop Start	                         Recursive Next Step	                            Handling Duplicates (nums.sort() first)
Subsets (e.g., LC 78, 90)	            At every recursive call (no return after appending)	    start_index	                         backtrack(i + 1, path)	                            if i > start_index and nums[i] == nums[i - 1]: continue
Combinations (e.g., LC 77, 39, 40)	    When len(path) == k or remaining_target == 0	        start_index	                         i + 1 (single use) i (unlimited reuse)	            if i > start_index and nums[i] == nums[i - 1]: continue
Permutations (e.g., LC 46, 47)	        When len(path) == len(nums)	                            0 (always scan from start)	         backtrack(path) + track a used boolean array/set	if used[i] or (i > 0 and nums[i] == nums[i - 1] and not used[i - 1]): continue
Grid / Board Search (e.g., LC 79, 51)	When word index hits end or row == n	                Valid (r, c) neighbors or columns	 backtrack(next_r, next_c)	                        cNo I Mark cell visited (e.g., board[r][c] = '#') before recursing, restore after


Concrete Examples in Action


1. Subsets (LeetCode 78)

Every node in the recursion tree is a valid subset, so you save path[:] immediately upon entering backtrack.
python
def subsets(nums):
    result = []

    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result
Use code with caution.

2. Permutations (LeetCode 46)

Order matters, so you always loop from index 0 and skip numbers already in your current path.
python
def permute(nums):
    result = []
    used = [False] * len(nums)

    def backtrack(path):
        if len(path) == len(nums):
            result.append(path[:])
            return

        for i in range(len(nums)):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])

            backtrack(path)

            path.pop()
            used[i] = False

    backtrack([])
    return result
Use code with caution.

Top Interview Mistakes to Avoid

• Appending path instead of path[:]: Lists are mutable in Python. 
Because path.pop() empties the list as recursion unwinds, result.append(path) will leave you with a list of empty arrays [[], [], ...] at the end. 
Always copy using path[:] or list(path).

• Forgetting to sort before skipping duplicates: The duplicate check nums[i] == nums[i - 1] only works if identical numbers sit next to each other. 
Always call nums.sort() before starting backtrack on problems like Subsets II or Combination Sum II.

• Missing early pruning: In target-sum problems, sort the array first and break early (if candidates[i] > remaining_target: break)
 instead of letting recursion go deeper into guaranteed dead ends.
If you have a specific LeetCode problem in mind (such as N-Queens, Word Search, or Palindrome Partitioning), 
let me know and I can walk through how to adapt the template for its exact constraints.


'''