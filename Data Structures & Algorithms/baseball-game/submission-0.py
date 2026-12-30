class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        res = 0

        for op in operations :

            if op == "+" :
                a = stack[-1]
                b = stack[-2]
                stack.append(a+b)
            
            elif op == "D":
                stack.append(2*stack[-1])
            
            elif op == "C":
                stack.pop()
            
            else :
                stack.append(int(op))
        
        for num in stack :
            res+= num
        
        return res
        