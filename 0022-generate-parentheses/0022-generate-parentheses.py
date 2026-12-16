class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans = []
        temp = []
        def generate(open, close):
            if open == n and close == n:
                ans.append("".join(temp))
                return
            
            if open <= n :
                temp.append("(")
                generate(open + 1, close)
                temp.pop()
            
            if close < open :
                temp.append(")")
                generate(open, close + 1)
                temp.pop()

        generate(0,0)
        return ans

        
        
        
        
        
        # result = []

        # def backtrack(current, open_count, close_count):
        #     # If we have used all n pairs
        #     if len(current) == 2 * n:
        #         result.append(current)
        #         return

        #     # Add opening bracket
        #     if open_count < n:
        #         backtrack(current + "(", open_count + 1, close_count)

        #     # Add closing bracket
        #     if close_count < open_count:
        #         backtrack(current + ")", open_count, close_count + 1)

        # backtrack("", 0, 0)

        # return result