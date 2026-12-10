
# 1. Near Hundred
def near_hundred(n):
    return abs(100-n) <= 10 or abs(200-n) <= 10

print(near_hundred(105))

# 2. Factorial
def fact(n):
    if n == 0 or n == 1:
        return 1
    return n * fact(n-1)

print(fact(5))