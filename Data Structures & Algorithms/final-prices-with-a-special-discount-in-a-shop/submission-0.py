class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        
        n = len(prices)
        res = [0] * n
        stack = []

        for idx in range(n-1, -1,-1):
            price = prices[idx]
            while stack and stack[-1] > price:
                stack.pop()  
            if stack :
                discount = price - stack[-1]
                res[idx] =  discount
            else:
                res[idx] = price
            stack.append(price)

        return res

