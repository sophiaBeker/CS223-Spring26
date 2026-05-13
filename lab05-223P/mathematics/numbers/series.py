#create sum function to find sum of a list
def sum(my_list):
    total = 0
    for value in my_list:
        total += value
    return total

#create average function to find average of a list
def average(my_list):
    if len(my_list) == 0:
        return 0
    return sum(my_list) / len(my_list)