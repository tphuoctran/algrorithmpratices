'''
https://leetcode.com/problems/word-search/description/
'''
'''
Intuition
    We want to build all combinations of numbers that add up to the target.
    Sort the array first so that we can cut off branch that exess the target

    Each number can be used multiple times, so at every index we have two choices:

        1 Include the current number - stay at the same index (because we can reuse it).
        2 Skip the current number - move to the next index.
    We explore all possible choices using backtracking.
    Whenever the running total equals the target, we store that combination.
    If the total becomes greater than the target or we run out of numbers, we stop exploring that path.

Algorithm
1 Define a recursive function dfs(i, currentList, total) where:

    i is the current index in nums
    currentList is the current combination being built
    total is the sum of numbers in currentList
2 If total == target, add a copy of currentList to the result and return.

3 If i goes out of bounds or total exceeds the target, return (stop exploring).

4 Choose to include nums[i]:

    Add nums[i] to currentList
    Call dfs(i, currentList, total + nums[i]) (stay at same index)
    Remove nums[i] (backtrack)
5 Choose to skip nums[i]:
    Call dfs(i + 1, currentList, total)

6 Start with dfs(0, [], 0) and return the result list.

'''
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = list()
        candidates.sort()

        def backtracking_dfs(start_idx, path, totalSum):
            #1 Base Case: found combination add to result, then return
            if totalSum == target:
                result.append(path.copy())
                return

            #2. Iterate through available choices
            for i in range(start_idx, len(candidates)):
                # Optional Pruning: Skip invalid choices or duplicates early
                # due to candidates, we an skip next, because the next element + total alway bigger than total
                if totalSum + candidates[i] > target:
                    break
    
                # 3. Choose: Add candidate to current path
                path.append(candidates[i])
    
                # 4. Explore: Recurse to build the rest of the path
                # Pass (i + 1) to avoid reusing the same element, or (i) to allow reuse
                backtracking_dfs(i, path, totalSum + candidates[i])
    
                # 5. Unchoose (Backtrack): Remove candidate to restore state
                path.pop()

        backtracking_dfs(0, [], 0)
        return result

#Case 1
candidates = [2,3,6,7]
target = 7
result = Solution.combinationSum(None, candidates, target)
print(result)

#Case 2
candidates = [2,3,5]
target = 8
result = Solution.combinationSum(None, candidates, target)
print(result)

#Case 3
candidates = [2]
target = 1
result = Solution.combinationSum(None, candidates, target)
print(result)
