class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        lower_s = s.lower()
        
        new_s = "".join(char for char in lower_s if char.isalnum())
        #print(new_s)
        reverse_s = new_s[::-1]
        #print(reverse_s)
        if new_s == reverse_s:
            return True
        return False
        
        
