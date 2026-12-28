def is_strong(n):
    total = 0
    for digit in str(n):
        fact = 0
        for i in range(1, int(digit) + 1):
            fact = max(fact, 1) * i
        total += fact
    return total == n
