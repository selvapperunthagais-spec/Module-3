import re

# ==============================================================================
# Module 3 - All 5 Python Programs
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. List : Sum of List Items
# ------------------------------------------------------------------------------
def q1_sum_of_list():
    print("--- 1. Sum of List Items ---")
    numbers = [10, 20, 30, 40, 50]
    total = sum(numbers)
    print("List:", numbers)
    print("Sum of list items:", total)


# ------------------------------------------------------------------------------
# 2. Regex: Filter Words Without the Letter 'e'
# ------------------------------------------------------------------------------
def q2_regex_filter():
    print("\n--- 2. Regex Filter Words Without 'e' ---")
    l1 = []
    items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']
    for i in items:
        if not re.search(r"e", i):
            l1.append(i)
    print("Original list:", items)
    print("Words without 'e':", l1)


# ------------------------------------------------------------------------------
# 3. Strings-Accept a string and remove the nth index value from the string
# ------------------------------------------------------------------------------
def remove(s):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a


def q3_remove_nth_char():
    print("\n--- 3. Remove Nth Index Character ---")
    s = input("Enter a string: ")
    print("Modified string:", remove(s))


# ------------------------------------------------------------------------------
# 4. Strings: Palindrome Check (Without Built-in Functions)
# ------------------------------------------------------------------------------
def q4_string_palindrome():
    print("\n--- 4. String Palindrome Check ---")
    s = "google"
    rev = s[::-1]
    if s == rev:
        print(s, "is a palindrome")
    else:
        print(s, "is not a palindrome")


# ------------------------------------------------------------------------------
# 5. Tuple: Check Element Existence
# ------------------------------------------------------------------------------
def q5_tuple_existence():
    print("\n--- 5. Tuple Element Existence ---")
    x = ('p', 'y', 't', 'h', 'o', 'n', 8, 3)
    print("Tuple:", x)
    print("Does 'n' exist in tuple?", 'n' in x)
    print("Does 8 exist in tuple?", 8 in x)


if __name__ == "__main__":
    q1_sum_of_list()
    q2_regex_filter()
    q3_remove_nth_char()
    q4_string_palindrome()
    q5_tuple_existence()
