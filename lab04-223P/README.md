# Laboratory 4: Advanced Data Structures, Looping Techniques, and Enhanced Dictionary Operations in Python
## Objective:
- Create a Python program to practice and demonstrate the following concepts:
    • Tuples and Sequences: Packing/unpacking tuples, handling empty tuples and one-item tuples.
    • Sets: Creating sets, performing membership tests, and using set comprehensions.
    • Dictionaries: Creating, updating, and merging dictionaries, using dictionary comprehensions, and applying dictionary methods.
    • Looping Techniques: Iterating over dictionaries with .items(), lists with enumerate(), pairing sequences with zip(), and looping in reverse or sorted order.
    • Conditions and Comparisons: Using membership operators, chained comparisons, Boolean logic (including short-circuit evaluation), and lexicographical ordering.
    • Additional Challenges: Merging multiple dictionaries and checking if a sequence is strictly increasing.
________________________________________
## Assignment Tasks
1. Create functions.py
At the top of the file, include your name, date, and a brief description of the file’s purpose as comments.
Implement the following functions. For each function, include:
•	Function name:
•	Description:
•	Arguments:
•	Return:
Make sure that the Arguments and Return sections are formatted so that the description for each item lines up correctly.
________________________________________
### A. Tuples and Sequences
1. Function name: `create_tuple(*args)`
    - Description: 
    Pack the provided arguments into a tuple and return it.
    - Arguments: 
    *args : A variable number of arguments to be packed into a tuple.
    - Return: 
    A tuple containing all the provided arguments.
2. Function name: `unpack_tuple(t)`
    - Description: Unpack the tuple into individual variables and return them as a list. (Assume the tuple has a fixed, known number of elements.)
    - Arguments: tuple `t` to be unpacked.
    - Return: a list of the unpacked elements.
3. Function name: `tuple_details(t)`
    - Description: Obtain the information of the length, first item, and last item of a tuple. Store into a dictionary
    - Arguments: tuple `t` whose details are to be extracted.
    - Return: A dictionary with keys such as `length`, `first`, and `last`. Handle an empty tuple by matching the value of `length`, `first`, and `last` with `0`, `None`, and `None`
________________________________________
### B. Set Operations
4. Function name: `create_set(iterable)`
    - Description: Create a set from the given iterable.
    - Arguments: iterable sequence from which to create a set.
    - Return: A set containing unique elements from the iterable.
5.	Function name: `unique_sorted(iterable)`
    - Description: Return a sorted list of unique elements from the provided iterable.
    - Arguments: an iterable that may contain duplicate elements.
    - Return: A sorted list of the unique elements.
________________________________________
### C. Dictionary Operations
7. Function name: `create_dictionary(pairs)`
    - Description: Create a dictionary from a list of key-value pair tuples.
    - Arguments: A list of tuples, where each tuple is a key-value pair. Ex: `[(a1,a2),(b1,b2),....]`
    - Return: a dictionary constructed from the provided pairs.
8. Function name: `update_dictionary(d, key, value)`
    - Description: Update the dictionary with the provided key-value pair. If the key exists, its value is overwritten.
    - Arguments:
    d : The dictionary to update.
    key : The key to update or add.
    value : The value associated with the key.
    - Return: The updated dictionary.
9. Function name: `delete_key(d, key)`
    - Description: 
    Remove the specified key from the dictionary. If the key does not exist, return a `"Key does not exist."` message.
    - Arguments:
    d : The dictionary from which to delete a key.
    key : The key to be removed.
    - Return: 
    The dictionary after removal of the key, or an error message if the
    key is not found.
10. Function name: `dict_comprehension_example(iterable)`
    - Description: Create a dictionary using comprehension that maps each element of the iterable to its square (if numeric) or its length (if a string).
    - Arguments: 
    iterable : An iterable containing numbers and/or strings.
    - Return:
    A dictionary with each element as a key and its corresponding computed value.
________________________________________
### D. Looping Techniques
12. Function name: `iterate_dictionary(d)`
    - Description: Iterate over the dictionary and return a list of formatted strings showing key-value pairs.
    - Arguments:
    d : The dictionary to iterate over.
    - Return: 
    A list of strings in the format `"key: value"`
13. Function name: `enumerate_list(lst)`
    - Description:
    Enumerate over the list and return a list of tuples containing the index and the corresponding element.
    - Arguments:
    lst : The list to enumerate.
    - Return:
    A list of tuples where each tuple is (index, element).
14. Function name: `zip_lists(lst1,lst2)`
    - Description:
    Pair elements from two lists using the zip function and return the resulting list of tuples.
    - Arguments:
    lst1 : The first list.
    lst2 : The second list.
    - Return:
    A list of tuples, each containing one element from lst1 and the corresponding element from lst2.
15. Function name: `reverse_and_sort(lst)`
    - Description:
    Return both a reversed version of the list and a sorted version of the list.
    - Arguments:
    lst : The list to be processed.
    - Return:
    A tuple with two lists:
        - The first is the reversed list.
        - The second is the sorted list.
________________________________________
### E. Conditions and Sequence Comparisons
16. Function name: `check_membership(sequence, value)`
    - Description:
    Check if a value exists within a sequence.
    - Arguments:
    sequence : The sequence to search.
    value : The value to check for.
    - Return:
    True if the value is found, otherwise False.
17. Function name: `chained_comparison(a,b,c)`
    - Description:
    Evaluate the chained comparison a < b and b == c and return the result.
    - Arguments:
    a : The first value.
    b : The second value.
    c : The third value.
    - Return:
    True if the comparison holds; otherwise, False.
18. Function name: `boolean_evaluation(a,b,c)`
    - Description: Evaluate the Boolean expression (a and not b) or c using short-circuit evaluation.
    - Arguments:
    a : A Boolean or value evaluated in a Boolean context.
    b : A Boolean or value evaluated in a Boolean context.
    c : A Boolean or value evaluated in a Boolean context.
    - Return:
    The result of the Boolean expression.
19. Function name: `compare_sequences(seq1, seq2)`
    - Description: Compare two sequences lexicographically.
    - Arguments:
    seq1 : The first sequence.
    seq2 : The second sequence.
    - Return:
    -1 if seq1 is less than seq2;
    0 if they are equal;
    1 if seq1 is greater than seq2.
20. Function name: `is_strictly_increasing(sequence)`
    - Description: Check if a sequence of numbers is strictly increasing(i.e., each element is less than the next one).
    - Arguments:
    sequence : A list or tuple of numbers.
    - Return:
    True if the sequence is strictly increasing, otherwise False.
21. Function name: `find_target(lst, target)`
    - Description: Find the index of an element that is equal to the target
    - Arguments:
    lst: A list of integers
    target: an integer
    - Return
    The index of the element that is equal to the target. If none is found, return -1

