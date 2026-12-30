class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = [0] * (2 * len(nums))

        for idx in range(len(res)):
            elementToInsert = nums[idx % len(nums)]
            res[idx] = elementToInsert
        return res