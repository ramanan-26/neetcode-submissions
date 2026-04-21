class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        
        freq_count = {}
        res = []

        for i in range(1, len(nums)+1): #to keep track of frequency of n nattural numbers
            freq_count[i] = 0
        
        for num in nums :
            freq_count[num] += 1 #increase the freqcount of the element that is in the nums
        
        for n in freq_count :
            if freq_count[n] == 0:
                res.append(n)
        return res
        
