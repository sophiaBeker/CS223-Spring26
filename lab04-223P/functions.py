# Name: Sophia Beker
# Date: 02/24/2026
# Description: has several functions to pack and unpack arguments into tuples,
# create and sort sets, delete and sort a dictionary, loop through lists,
# compare entries, and find arguments sequentially.


def create_tuple(*args):
    # Function name: create_tuple
    # Description: pack provided arguments into a tuple
    # Arguments:
    #    *args (number of arguments to be packed)
    # Return:
    #    tuple (tuple containing all provided arguments)
    return tuple(args)

def unpack_tuple(t):
    # Function name: unpack_tuple
    # Description: unpack the tuple, return elements as a list.
    # Arguments:
    #    t (tuple to be unpacked)
    # Return:
    #    list (list of unpacked elements)
    return [item for item in t]

def tuple_details(t):
    # Function name: tuple_details
    # Description: return length, first item, and last item of tuple.
    # Arguments:
    #    t (tuple whose details are returned)
    # Return:
    #    dict (dictionary with keys for what is returned)
    if len(t) == 0:
        return {"length": 0, "first": None, "last": None}

    return {
        "length": len(t),
        "first": t[0],
        "last": t[-1]
    }


def create_set(iterable):
    # Function name: create_set
    # Description: Create a set from iterable.
    # Arguments:
    #    iterable (given sequence)
    # Return:
    #    set (Unique elements from iterable)
    return set(iterable)

def unique_sorted(iterable):
    # Function name: unique_sorted
    # Description: return a sorted list from iterable
    # Arguments:
    #    iterable (iterable that may have duplicates)
    # Return:
    #    list (sorted unique elements from the set)
    return sorted(set(iterable))


def create_dictionary(pairs):
    # Function name: create_dictionary
    # Description: create a dictionary from key-value pair tuples
    # Arguments:
    #    pairs (list of tuples in a key-value pair)
    # Return:
    #    dict (Constructed dictionary)
    return dict(pairs)

def update_dictionary(d, key, value):
    # Function name: update_dictionary
    # Description: update or add a pair.
    # Arguments:
    #    d (dictionary to update)
    #    key (key to add/update)
    #    value (value associated with key)
    # Return:
    #    dict (updated dictionary)
    d[key] = value
    return d

def delete_key(d, key):
    # Function name: delete_key
    # Description: remove key from dictionary
    # Arguments:
    #    d   (dictionary to change)
    #    key (key to remove)
    # Return:
    #    dict/str (either updated dictionary or error string)
    if key in d:
        del d[key]
        return d
    return "Key does not exist."

def dict_comprehension_example(iterable):
    # Function name: dict_comprehension_example
    # Description: map elements to square (numbers) or length (strings).
    # Arguments:
    #    iterable (iterable with varying data types)
    # Return:
    #    dict (updated dictionary)
    return {
        x: (x ** 2 if isinstance(x, (int, float)) else len(x))
        for x in iterable
        if isinstance(x, (int, float, str))
    }


def iterate_dictionary(d):
    # Function name: iterate_dictionary
    # Description: iterate through dictionary
    # Arguments:
    #    d (dictionary to iterate through)
    # Return:
    #    list (list of formatted strings "key: value")
    return [f"{k}: {v}" for k, v in d.items()]

def enumerate_list(lst):
    # Function name: enumerate_list
    # Description: enumerate list elements with indices.
    # Arguments:
    #    lst (list to enumerate)
    # Return:
    #    list (list of tuples (index, element))
    return list(enumerate(lst))

def zip_lists(lst1, lst2):
    # Function name: zip_lists
    # Description: pair elements from two lists.
    # Arguments:
    #    lst1 (list 1)
    #    lst2 (list 2)
    # Return:
    #    list (list of paired tuples)
    return list(zip(lst1, lst2))

def reverse_and_sort(lst):
    # Function name: reverse_and_sort
    # Description: return reversed and sorted versions of list.
    # Arguments:
    #    lst list to sort & reverse
    # Return:
    #    tuple (reversed_list, sorted_list)
    reversed_list = list(reversed(lst))
    sorted_list = sorted(lst)
    return (reversed_list, sorted_list)


def check_membership(sequence, value):
    # Function name: check_membership
    # Description: check if value exists in sequence.
    # Arguments:
    #    sequence (sequence to search)
    #    value (value to test)
    # Return:
    #    bool (true if found, otherwise false)
    return value in sequence

def chained_comparison(a, b, c):
    # Function name: chained_comparison
    # Description: evaluate a < b and b == c.
    # Arguments:
    #    a (value 1)
    #    b (value 2)
    #    c (value 3)
    # Return:
    #    bool (true/false based on evaluation)
    return a < b and b == c

def boolean_evaluation(a, b, c):
    # Function name: boolean_evaluation
    # Description: evaluate (a and not b) or c.
    # Arguments:
    #    a (value 1)
    #    b (value 2)
    #    c (value 3)
    # Return:
    #    bool (true/false based on evaluation)
    return (a and not b) or c

def compare_sequences(seq1, seq2):
    # Function name: compare_sequences
    # Description: compare two sequences
    # Arguments:
    #    seq1 (sequence 1)
    #    seq2 (sequence 2)
    # Return:
    #    int (-1 if seq1 < seq2, 0 if equal, 1 if seq1 > seq2)
    if seq1 < seq2:
        return -1
    elif seq1 == seq2:
        return 0
    return 1

def is_strictly_increasing(sequence):
    # Function name: is_strictly_increasing
    # Description: check if sequence is strictly increasing
    # Arguments:
    #    sequence (list/tuple of numbers)
    # Return
    #    bool (true if strictly increasing, false otherwise)
    return all(sequence[i] < sequence[i + 1] for i in range(len(sequence) - 1))

def find_target(lst, target):
    # Function name: find_target
    # Description find index of element equal to target.
    # Arguments:
    #    lst (list of ints)
    #    target (int to find)
    # Return:
    #    int (index of target, otherwise -1)
    for index, value in enumerate(lst):
        if value == target:
            return index
    return -1