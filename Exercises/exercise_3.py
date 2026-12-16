import math

def find_next_square(sq):
    # Return the next square if sq is a square, -1 otherwise
    if math.sqrt(sq).is_integer(): # with this built int function I know whether if the input is an integer or not
        sqrt_new = math.sqrt(sq)
        next_square = (sqrt_new + 1) ** 2
        return next_square
    return -1


print(find_next_square(121))