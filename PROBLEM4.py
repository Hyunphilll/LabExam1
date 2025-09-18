def isPalindrome(valStr):
    """
    This function checks if the given string is a palindrome.
    A palindrome is a word, phrase, or sequence that reads the same backwards as forwards.
    """
    return valStr == valStr[::-1]


def toBinaryIfNumber(value):
    """
    This function converts the given value to its binary equivalent if it's a number.
    If the value is numeric, it returns the binary string; otherwise, it returns None.
    """
    if value.isdigit():

        return bin(int(value))[2:]
    return None


def main():

    user_input = input("Please enter a word or a number: ")
    binary_rep = toBinaryIfNumber(user_input)
    is_inputpalindrome = isPalindrome(user_input)


    is_binary_palindrome = False
    if binary_rep is not None:
        is_binary_palindrome = isPalindrome(binary_rep)


    print(f"Is the input '{user_input}' a palindrome? {'Yes' if is_input_palindrome else 'No'}")

    if binary_rep:
        print(f"Binary equivalent of the number is {binary_rep}")
        print(f"Is the binary equivalent '{binary_rep}' a palindrome? {'Yes' if is_binary_palindrome else 'No'}")
    else:
        print("The input was not a number, so no binary equivalent to check.")



if __name__ == "__main__":
    main()
    main()