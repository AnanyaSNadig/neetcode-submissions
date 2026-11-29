class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        
        def dfs(i, cur, total):
            # two base cases
            if total == target:
                res.append(cur.copy())
                return

            if total > target or i >= len(candidates):
                return

            # include the current element, but no reusing the current element
            cur.append(candidates[i])
            dfs(i + 1, cur, total + candidates[i])

            # do not include the current element and any value duplicates
            cur.pop()
            while (i + 1) < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1, cur, total)

        dfs(0, [], 0)
        return res