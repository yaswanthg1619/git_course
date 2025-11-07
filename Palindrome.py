def is_palindrome(s):
    # Converting to lowercase and removing spaces
    s = s.lower().replace(" ", "")
    # Checking Palindrome
    return s == s[::-1]

# Input from the user
text = input("Enter a word or phrase to check if it's a palindrome: ")

#  Results
if is_palindrome(text):
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is not a palindrome")

