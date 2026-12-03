class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
      set_num = set(nums)
      if len(set_num)!= len(nums):
        return True
      else:
        return False