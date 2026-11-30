class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # 3 rules
        # 1. add an open parenthesis if openN < n
        # 2. add a closing parenthesis if closedN < openN
        # 3. it is valid iff openN == closedN == n

        res = []
        stack = []

        def backtrack(openN, closedN):
            if openN == closedN == n:
                res.append("".join(stack))
                return

            if openN < n:
                stack.append("(")
                backtrack(openN + 1, closedN)
                stack.pop()

            if closedN < openN:
                stack.append(")")
                backtrack(openN, closedN + 1)
                stack.pop()

        backtrack(0, 0)
        return res