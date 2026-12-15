try:
    # Code that might raise an exception
    number = int(input("Enter a number: "))
    result = 10 / number
except ValueError:
    # Runs if input cannot be converted to an integer
    print("Invalid input: please enter a valid integer.")
except ZeroDivisionError as e:
    # Runs if dividing by zero; 'e' holds the exception instance
    print(f"Math error: {e}")
else:
    # Runs ONLY if no exception occurred in the try block
    print(f"Result is {result}")
finally:
    # Always runs, whether an exception occurred or not (used for cleanup)
    print("Execution complete.")