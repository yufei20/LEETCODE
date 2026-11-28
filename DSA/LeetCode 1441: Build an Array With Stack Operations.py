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
