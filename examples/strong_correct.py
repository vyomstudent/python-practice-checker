import math

def is_strong(n):
    total = 0
    for digit in str(n):
        total += math.factorial(int(digit))
    return total == n
