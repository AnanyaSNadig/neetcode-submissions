class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # recursive approach
        # O(n!) - time and space complexity

        perms = [[]]

        for n in nums:
            new_perms = []
            for p in perms:
                for i in range(len(p) + 1):
                    pCopy = p.copy()
                    pCopy.insert(i, n)
                    new_perms.append(pCopy)
            perms = new_perms
        return perms