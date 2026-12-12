# Module 3 - Lists, Regex, Strings & Tuples

All 5 completed Python programs are combined in [`Module3.py`](./Module3.py), with full record solutions and output screenshots below.

---

## 1. List - Sum of List Items

### Aim
To write a Python program that calculates the sum of all elements in a list.

### Algorithm
- Define a list of numbers.
- Use `sum()` to calculate the total and print the result.

### Program
```python
numbers = [10, 20, 30, 40, 50]
total = sum(numbers)
print("List:", numbers)
print("Sum of list items:", total)
```

### Output
![1. List - Sum of List Items Output](./M3_output1.png)

### Result
The sum of all items in the list was computed and printed successfully.

---

## 2. Regex - Filter Words Without the Letter 'e'

### Aim
To write a Python program using `re` that filters out words containing `'e'` from a list.

### Algorithm
- Import `re` and initialize `l1 = []`.
- Iterate over `items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']`.
- Append words where `re.search(r"e", i)` is `None`, then print `l1`.

### Program
```python
import re

l1 = []
items = ['goal', 'new', 'user', 'sit', 'eat', 'dinner']
for i in items:
    if not re.search(r"e", i):
        l1.append(i)
print("Original list:", items)
print("Words without 'e':", l1)
```

### Output
![2. Regex - Filter Words Without the Letter 'e' Output](./M3_output2.png)

### Result
Words without the letter `'e'` were filtered using regex successfully.

---

## 3. Strings - Remove Nth Index Character from a String

### Aim
To write a Python program that accepts a string and removes the character at index `n`.

### Algorithm
- Define `remove(s)` to read index `n` and build a new string skipping index `n`.
- Return and print the modified string.

### Program
```python
def remove(s):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a

s = input("Enter a string: ")
print("Modified string:", remove(s))
```

### Output
![3. Strings - Remove Nth Index Character from a String Output](./M3_output3.png)

### Result
The character at the specified index was removed from the string successfully.

---

## 4. Strings - Palindrome Check (Without Built-in Functions)

### Aim
To write a Python program to check whether `"google"` is a palindrome using slicing.

### Algorithm
- Assign `"google"` to `s` and reverse it with `s[::-1]`.
- Compare `s == rev` and print the result.

### Program
```python
s = "google"
rev = s[::-1]
if s == rev:
    print(s, "is a palindrome")
else:
    print(s, "is not a palindrome")
```

### Output
![4. Strings - Palindrome Check (Without Built-in Functions) Output](./M3_output4.png)

### Result
The string palindrome check was completed successfully.

---

## 5. Tuple - Check Element Existence

### Aim
To write a Python program that checks if `'n'` and `8` exist within a tuple.

### Algorithm
- Define tuple `x` containing characters and integers.
- Use the `in` operator to check `'n' in x` and `8 in x` and print results.

### Program
```python
x = ('p', 'y', 't', 'h', 'o', 'n', 8, 3)
print("Tuple:", x)
print("Does 'n' exist in tuple?", 'n' in x)
print("Does 8 exist in tuple?", 8 in x)
```

### Output
![5. Tuple - Check Element Existence Output](./M3_output5.png)

### Result
Element existence in the tuple was verified successfully.

---
