# main.py
import exceptions_lab

if __name__ == "__main__":

    #divide_numbers
    print("divide_numbers(10, 2):", exceptions_lab.divide_numbers(10, 2))
    #expected: 5.0

    print("divide_numbers(10, 0):", exceptions_lab.divide_numbers(10, 0))
    #expected: Error: Division by zero

    #parse_int
    print("parse_int('123'):", exceptions_lab.parse_int("123"))
    #expected: 123

    print("parse_int('abc'):", exceptions_lab.parse_int("abc"))
    #expected: Error: Invalid integer

    #custom_exception
    try:
        print("custom_exception(7):", exceptions_lab.custom_exception(7))
        #expected: 7 (prime)

        print("custom_exception(8):", exceptions_lab.custom_exception(8))
        #expected: raises PrimeNotFoundError

    except exceptions_lab.PrimeNotFoundError as e:
        print("Caught Exception:", e)

    #palindrome_exception
    print("palindrome_exception('madam'):", exceptions_lab.palindrome_exception("madam"))
    #expected: madam

    print("palindrome_exception('hello'):", exceptions_lab.palindrome_exception("hello"))
    #expected: cannot find palindrome

    print("palindrome_exception(12321):", exceptions_lab.palindrome_exception(12321))
    #expected: cannot find palindrome (ValueError handled)

    #chain_exception
    try:
        exceptions_lab.chain_exception("non_existent_file.txt")
        #expected: raises chained exception
    except Exception as e:
        print("Caught chained exception:", e)

    #cleanup
    print("Running cleanup function:")
    exceptions_lab.cleanup("test_file.txt")
    #expected: "Cleanup complete" printed regardless

    #type_error
    print("type_error(5, 3):", exceptions_lab.type_error(5, 3))
    #expected: 8

    print("type_error(5, 'a'):", exceptions_lab.type_error(5, "a"))
    #expected: Error: Incompatible types for addition