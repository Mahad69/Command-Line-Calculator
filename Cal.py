# A simple command-line calculator program
# This function calculates the sum of two numbers
def AddNumbers(num1, num2):
    """Returns the sum of two inputs."""
    # Using a print() here instead of returning may be flagged by some linters for side effects
    result = num1 + num2 
    print(f"The result is: {result}")
    return result

# Function to subtract two numbers (with a small logic issue for linter)
def subtract_numbers(x, y):
    """Subtracts y from x."""
    return x - y

# Main execution logic
if __name__ == "__main__":
    # The string conversion here might raise a static analysis warning about input validation
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    
    # Example 1: Call AddNumbers
    AddNumbers(a, b) # Note the mixed case function name

    # Example 2: Call subtract_numbers
    diff = subtract_numbers(a, b)
    print(f"The difference is: {diff}")
    
    # Unused variable (potential linter flag)
    unused_var = "I am not used"