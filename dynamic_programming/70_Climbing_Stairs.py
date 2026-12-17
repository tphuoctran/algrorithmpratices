'''
https://leetcode.com/problems/climbing-stairs/description/
'''
'''
Intuition

Top-Down DP (Recursion + Array Memoization)
Step 1: Define the state

    dp(i) = number of ways to reach step i.

Step 2: Base cases
    - dp(0) = 1: One way to stay at the ground.
    - dp(1) = 1: One way to reach the first step.

Step 3: Choices
    To reach step i, you can:
    - Come from step i - 1
    - Come from step i - 2

Step 4: Recurrence

    dp(i)=dp(i-1)+dp(i-2)

Algorithm
1.  Init men with all values is -1
2.  Define dp(i) funtion, i is number of step need to climb to finish
    If i == n, return 1 (valid way).
    If i > n, return 0 (invalid path).
    If cache[i] != -1, return the cached value.
3. Otherwise:
    Compute dfs(i + 1) + dfs(i + 2)
    Store the result in cache[i]
4.Return dfs(0) as the final answer.
'''
class Solution:
    def climbStairs(self, n: int) -> int:
        # Initialize memo array
        mem = [-1] * (n + 1)

        # 1. STATE
        # dp(i) = number of ways to reach step i
        def dp(i):

            # 2. BASE CASE
            if i == 0 or i == 1:
                return 1

            # 3. MEMO CHECK
            if mem[i] != -1:
                return mem[i]

            # 4. CHOICES + 5. STORE
            mem[i] = dp(i - 1) + dp(i - 2)

            # 6. RETURN
            return mem[i]

        # 7. STARTING STATE
        return dp(n)

    def climbStairs_bottom_up(self, n: int) -> int:

        # 1. STATE
        # dp[i] = number of ways to reach step i

        # 2. INITIALIZE
        dp = [0] * (n + 1)
        dp[0] = 1
        if n >= 1:
            dp[1] = 1

        # 3. ITERATION ORDER
        # Calculate from step 2 up to step n
        for i in range(2, n + 1):

            # 4. TRANSITION
            dp[i] = dp[i - 1] + dp[i - 2]

        # 5. RETURN
        return dp[n]
n = 3
result = Solution.climbStairs(None, n)
print(f"Output = {result}")