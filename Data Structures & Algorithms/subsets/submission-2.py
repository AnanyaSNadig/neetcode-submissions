class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Backtracking solution
        res = []
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return

            # including nums[i] - left branch
            subset.append(nums[i])
            dfs(i + 1)

            # not including nums[i] - right branch
            subset.pop()
            dfs(i + 1)

        dfs(0)
        return res