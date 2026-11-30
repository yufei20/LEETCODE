class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        
        number = "".join(map(str, digits))
        #print(number)
        new_number = int(number) + 1
        #print(new_number)
        new_digits = []
        for i in str(new_number):
            new_digits.append(int(i))
        #print(new_digits)
        return new_digits
