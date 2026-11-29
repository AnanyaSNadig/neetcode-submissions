class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        
        def dfs(i, cur, total):
            # two base cases
            if total == target:
                res.append(cur.copy())
                return

            if i >= len(nums) or total > target:
                return

            # include nums[i]
            cur.append(nums[i])
            dfs(i, cur, total + nums[i])

            # not include nums[i]
            cur.pop()
            dfs(i + 1, cur, total)

        dfs(0, [], 0)
        return res