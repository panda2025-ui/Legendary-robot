# def is_palindrome(item):
#     """check if an item is a palindrome."""
#     cleaned_item=''.join (e for e in item if e.isalnum()).lower()
#     return cleaned_item==cleaned_item [::-1]
# def check_palindrome(my_list):
#     """check each item in the list and print the result."""
#     for item in my_list:
#         if is_palindrome(item):
#             print(f"'{item}' is a palindrome")
#         else:
#             print(f"'{item}'is not a palindrome")
# my_list=["dog","melon","church","i love you"]
# check_palindrome(my_list)
# # ASSIGNMENT PART B
# def is_palindrome(item):
#     """check if an item is a palindrome."""
#     cleaned_item=''.join(e for e in item if e.isalnum()).lower()
#     return cleaned_item==cleaned_item[::-1]
# def check_palindrome(my_list):
#     """check each item in the list and print the result."""
#     for item in my_list:
#         if is_palindrome(item):
#             print(f"'{item}' is not a palindrome")
#         else:
#             print(f"'{item}' is not a palindrome")
# my_list=["mummy","hannah","murder for a jar of red rum","mom","seagull","tomato","no melon","some men interpret nine memos","madam"]
# check_palindrome(my_list)

#   Compares two numbers A and B, then subtracts the smaller from the larger
a=15
b=10
difference=a-b
if a>b:
    print(difference)

