class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

        noDups = set()
        for n in nums:
            if n not in noDups:
                noDups.add(n)
        i = 1
        while i in noDups:
            i += 1
        return i
            

        