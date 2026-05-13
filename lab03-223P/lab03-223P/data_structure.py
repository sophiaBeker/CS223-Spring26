def append_item(my_list, item):
    my_list.append(item)
    return my_list

def insert_item(my_list, index, item):
    my_list.insert(index, item)
    return my_list

def remove_item(my_list, item):
    if item in my_list:
        my_list.remove(item)
    return my_list

def pop_item(my_list, index=-1):
    if len(my_list) > 0:
        my_list.pop(index)
    return my_list

def clear_list(my_list):
    my_list.clear()
    return my_list

def sort_list(my_list):
    my_list.sort()
    return my_list

def reverse_list(my_list):
    my_list.reverse()
    return my_list

def index_of_item(my_list, item):
    if item in my_list:
        return [my_list.index(item)]
    return [-1]

def count_item(my_list, item):
    return [my_list.count(item)]

def slice_list(my_list, start, end):
    return my_list[start:end]

def delete_item(my_list, item):
    if item in my_list:
        index = my_list.index(item)
        del my_list[index]
    return my_list

def push_stack(stack, item):
    stack.append(item)
    return stack

def pop_stack(stack):
    if len(stack) > 0:
        stack.pop()
    return stack

def enqueue(queue, item):
    queue.append(item)
    return queue

def dequeue(queue):
    if len(queue) > 0:
        queue.pop(0)
    return queue