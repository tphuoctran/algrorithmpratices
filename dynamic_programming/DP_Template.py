'''
1. Top-Down DP formula (Recursion + Memoization)
Remember this sequence:
Top-Down
State → Base Case → Memo Check → Choices → Store → Return

Universal template: 1D DP

def solve(nums):
    n = len(nums)

    # 1. Initialize memo
    memo = [-1] * n

    def dp(i):
        # 2. Base case
        if i >= n:
            return 0

        # 3. Memoization check
        if memo[i] != -1:
            return memo[i]

        # 4. Choices
        choice1 = ...
        choice2 = ...

        # 5. Recurrence: combine choices
        memo[i] = max(choice1, choice2)

        # 6. Return stored result
        return memo[i]

    # 7. Starting state
    return dp(0)

Remember this reusable formula
Whenever you solve a Top-Down DP problem, follow this order:
1. STATE
   What does dp(i) represent?
   Your dp(i) must represent the answer to that subproblem.
    Reusable State formula
    dp(state) = answer to the subproblem represented by state

2. BASE CASE
   When can I immediately return an answer?
3. MEMO CHECK
   Have I already solved this state?
4. CHOICES
   What decisions can I make?
5. STORE
   Save the result in mem[i].
6. RETURN
   Return the stored result.
   
Final answer = dp(initial_state)
Top-Down: What to define for every problem

Step	        Question
State	        What does dp(i) represent?
Base case	    When should recursion stop?
Choices	        What decisions can I make?
Recurrence	    How do I combine the choices?
Memo	        What results should I store?
Starting state	Should I call dp(0), dp(n), or something else?

2. Bottom-Up DP formula (Iteration + Tabulation)
Remember this sequence:

Bottom-Up
State → Initialize → Iteration Order → Transition → Return

Universal template: 1D DP
    # 1. Initialize DP array
    dp = [0] * (n + 1)

    # 2. Base cases
    dp[0] = ...

    # 3. Determine iteration order
    for i in range(1, n + 1):

        # 4. Transition
        choice1 = ...
        choice2 = ...

        dp[i] = max(choice1, choice2)

    # 5. Return answer
    return dp[n]

Bottom-Up:          What to define for every problem
Step	            Question
State	            What does dp[i] represent?
Initialization	    What are the base values?
Iteration order	    Forward or backward?
Transition	        How do I calculate dp[i]?
Answer	            Which index contains the result?

3. How to convert Top-Down into Bottom-Up

This is the most important formula to understand.
Top-Down	                    Bottom-Up
dp(i)	                        dp[i]
Recursive call	                Array lookup
Base case	                    Array initialization
memo[i]	                        dp[i]
Recursion determines order	    Loop determines order
return dp(0)	                return dp[0] (or another target)

Conversion example: House Robber

Top-Down recurrence:

dp(i)=max(dp(i+1),nums[i]+dp(i+2))

Bottom-Up recurrence:

dp[i]=max(dp[i+1],nums[i]+dp[i+2])

The recurrence stays the same. Only the execution changes.

# Top-Down
memo = [-1] * n

# Bottom-Up
dp = [0] * (n + 2)


Why n + 2 in House Robber? Because the transition accesses dp[i+2], including the final boundary states.

4. Templates for different DP dimensions

1D DP
State: dp(i) or dp[i]
# Top-Down
memo = [-1] * (n + 1)

# Bottom-Up
dp = [0] * (n + 1)
Examples: Climbing Stairs, House Robber, Decode Ways.

2D DP
State: dp(i, j) or dp[i][j]
# Top-Down
memo = [[-1] * (n + 1) for _ in range(m + 1)]

# Bottom-Up
dp = [[0] * (n + 1) for _ in range(m + 1)]
Examples: LCS, Edit Distance, Unique Paths.

3D DP
State: dp(i, j, k) or dp[i][j][k]
# Top-Down
memo = [
    [[-1] * (k + 1) for _ in range(n + 1)]
    for _ in range(m + 1)
]

# Bottom-Up
dp = [
    [[0] * (k + 1) for _ in range(n + 1)]
    for _ in range(m + 1)
]

Examples: Some advanced Knapsack and stock problems.

5. Array size formula
Memorize this:

{Array Size}={Largest Index} + 1


Largest index accessed	    Array size
n-1	                        n
n	                        n+1
n+1	                        n+2
n+2	                        n+3
For 2D arrays, apply the same rule independently to each dimension.

The most important thing to memorize:
- Top-Down: State → Base → Memo → Choices → Recurrence → Return
- Bottom-Up: State → Initialize → Order → Transition → Return
Don't memorize individual solutions. Learn to identify the state and recurrence. Those two things are the foundation of almost every DP problem.
'''

'''
Complete rule to remember
What you need to access	    Array size
memo[0] through memo[n-1]	n
memo[0] through memo[n]	    n + 1
memo[0] through memo[n+1]	n + 2
'''

'''
Important rule
The array size depends on the largest index you access, not whether you use Top-Down or Bottom-Up.

{Array size} = {Largest index} + 1


For example:
- Largest index n - 1 → size n
- Largest index n → size n + 1
- Largest index n + 1 → size n + 2
'''

def rob(nums):
    n = len(nums)
    memo = [-1] * n

    def dp(i):
        if i >= n:
            return 0

        if memo[i] != -1:
            return memo[i]

        skip = dp(i + 1)
        take = nums[i] + dp(i + 2)

        memo[i] = max(skip, take)
        return memo[i]

    return dp(0)

def solve(nums):
    n = len(nums)

    # 1. Initialize DP array
    dp = [0] * (n + 2)

    # 2. Base cases
    # dp[n] = 0
    # dp[n+1] = 0

    # 3. Determine iteration order
    for i in range(n - 1, -1, -1):

        # 4. Transition
        skip = dp[i + 1]
        take = nums[i] + dp[i + 2]

        dp[i] = max(skip, take)

    # 5. Return answer
    return dp[0]