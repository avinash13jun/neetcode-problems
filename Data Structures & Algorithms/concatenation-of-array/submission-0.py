class Solution:
    x: List[int]

    def getConcatenation(self, nums: List[int]) -> List[int]:
        self.x = nums.copy()
        self.x.extend(nums)
        return self.x
        