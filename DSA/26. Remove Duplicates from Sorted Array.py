26. Remove Duplicates from Sorted Array

class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = 1

        while right < (len(nums)):
            if nums[left] == nums[right]:
                right +=1
            else:
                left+=1
                nums[left] = nums[right]
                right +=1
                    
        return left+1


            
        
