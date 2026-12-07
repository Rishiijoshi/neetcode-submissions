class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
      set_num = set(nums)
      return (len(set_num) != len(nums))
      