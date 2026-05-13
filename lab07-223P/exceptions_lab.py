# exceptions_lab.py

def divide_numbers(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        return "Error: Division by zero"

def parse_int(value):
    try:
        return int(value)
    except ValueError:
        return "Error: Invalid integer"

class PrimeNotFoundError(Exception):
    pass

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def custom_exception(value):
    if not is_prime(value):
        raise PrimeNotFoundError(f"{value} is not a prime number and is not allowed")
    return value

def palindrome_exception(value):
    if isinstance(value, int):
        raise ValueError("Integers are not allowed")

    try:
        if isinstance(value, str) and value == value[::-1]:
            return value
        return "cannot find palindrome"

    except Exception:
        return "cannot find palindrome"

def chain_exception(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError as e:
        raise Exception("Chained Exception: File operation failed") from e

def cleanup(filename):
    file = None
    try:
        file = open(filename, "w")
        file.write("Testing cleanup function.")
    finally:
        if file:
            file.close()
        print("Cleanup complete")

def type_error(a, b):
    try:
        return a + b
    except TypeError:
        return "Error: Incompatible types for addition"