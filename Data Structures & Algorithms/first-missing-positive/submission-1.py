class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

        noDups = set()
        maxi = nums[0]

        for n in nums:
            if n not in noDups:
                noDups.add(n)
            
            if n > maxi:
                maxi = n
        
        if maxi <= 0:
            maxi = 1
        
        for i in range(1, maxi+1):

            if i not in noDups:
                return i
        
        return maxi+1
        