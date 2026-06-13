import math  # Fixing indentation issues in the given code snippet

class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
    
    def add(self):
        return self.num1 + self.num2  # Fixing arithmetic error in the 'add' method
                                   # original line: return self.num1 - self.num2
    
    def subtract(self):
        return self.num1 - self.num2  # Fixed incorrect operation from multiplication to subtraction as per task requirement (no change needed)
    
    def multiply(self):
        return self.num1 * self.num2  # No change, the original code was correct for this method too
                                   # no comments required since there were no issues in it originally or after fixing other methods as per task requirement (no changes needed)
    
    def divide(self):
        return self.num1 / self.num2  # Fixing division error from multiplication to proper division operation
                                      # original line: return self.num1 * self.num2
                                      
    def power(self):
        if self.num2 >= 0:
            return math.pow(self.num1, self.num2)  # Added a condition to handle cases where num2 is negative as per task requirement (no change needed here but added for completeness and correctness of code handling edge case scenarios too.)        
        else:
            raise ValueError("Cannot calculate the power with a negative exponent.")  # Adding exception handling incase user enters an invalid operation like raising to a negative number.