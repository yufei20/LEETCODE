class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums_dict = Counter(nums)

        for key, value in nums_dict.items():
            if value == 1:
                return key
        
