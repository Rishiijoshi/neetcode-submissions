class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
      set_num = set(nums)
      ans = (len(set_num) != len(nums))
      return ans