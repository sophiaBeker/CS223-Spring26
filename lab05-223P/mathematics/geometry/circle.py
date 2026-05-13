import math                                  #import to use pi

#create circumference function to find circumference
def circumference(radius):
    #C = 2*pi*r
    return 2 * math.pi * radius

#create area function to find area
def area(radius):
    #A = pi*r^2
    return math.pi * radius * radius

#create sphere function to return volume of a sphere
def sphere(radius):
    #V = (4/3)*pi*r^3
    return (4/3) * math.pi * radius**3