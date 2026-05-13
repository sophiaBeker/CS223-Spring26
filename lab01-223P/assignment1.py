def quadratic(a, b, c):
    #quadratic = (-b +- sqrt(b^2 - 4ac)) / 2a
    root1 = (-b + pow(((pow(b, 2)) - (4 * a * c)), 0.5)) / (2 * a)          #Finding the square root by putting the value to the power of 1/2
    root2 = (-b - pow(((pow(b, 2)) - (4 * a * c)), 0.5)) / (2 * a)
    return root1, root2

def pythagorean_theorem(a, b):
    #pythag theorem = a^2 + b^2 = c^2
    c = pow((pow(a, 2) + pow(b, 2)), 0.5)
    return c

def list_creation(name, food, drink):
    string_list = [name, food, drink]                                       #I looked up the syntax on how to create a list
    return string_list

def reverse_name(name):                                                     #I asked chatgpt what methods I could use to reverse a name, and it suggested loops
    reversed_str = ""
    for char in name:
        reversed_str = char + reversed_str
    return reversed_str

    
def swap_element(my_list, index1, index2):
    my_list[index1], my_list[index2] = my_list[index2], my_list[index1]     #I looked up how to swap elements in a list
    #no return in the instructions?

#examples!
print(quadratic(2, 7, 3))
print(pythagorean_theorem(15, 8))
print(list_creation("Sophia", "Pizza", "Coca-Cola"))
print(reverse_name("Sophia"))
my_list = ["rings", "earrings", "necklaces", "bracelets"]
swap_element(my_list, 0, 1)
print(my_list)