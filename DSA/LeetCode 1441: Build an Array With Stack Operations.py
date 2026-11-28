class Solution:
    def buildArray(self, target, n):
        operations = []
        current_num = 1
        
        for num in target:
            # Push and immediately Pop any numbers from the stream not in target
            while current_num < num:
                operations.append("Push")
                operations.append("Pop")
                current_num += 1
            
            # Push the matching number and keep it
            operations.append("Push")
            current_num += 1
            
        return operations




===============================
manual code:
class Solution(object):
    def buildArray(self, target, n):
        """
        :type target: List[int]
        :type n: int
        :rtype: List[str]
        """
        stream = 1
        j = 0
        output = []
        s = []
        
        for i in range(1,n+1):
            if target == s:
                return output
            else:
                output.append("Push")
                s.append(i)
                if stream != target[j]:
                    output.append("Pop")
                    s.pop()
                else:
                    j += 1
                stream += 1
        
        return output
        ##################### 
class Solution(object):
    def buildArray(self, target, n):
        stream = 1
        output = []
        index = 0
        for i in range(0, target[-1]): 
            output.append("Push")

            if stream != target[index]: 
                output.append("Pop")
            else:
                index += 1

            stream += 1

        return output

