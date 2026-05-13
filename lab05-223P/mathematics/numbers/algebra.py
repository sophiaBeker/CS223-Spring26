import math                                             #import math to use sqrt

#create quadratic function to find 2 roots from 3 numbers
def quadratic(a, b, c):
    #(a +- sqrt(b^2 -4ac)) / 2a
    discriminant = b**2 - 4*a*c

    root1 = (-b + math.sqrt(discriminant)) / (2*a)
    root2 = (-b - math.sqrt(discriminant)) / (2*a)

    return (root1, root2)