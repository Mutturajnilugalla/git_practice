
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


# Given a string, return a new string where "not " has been added to the front. However, if the string already begins with "not", return the string unchanged.
def not_string(str):
  if str[:3]=="not":
    return str
  return "not "+str



# Given a non-empty string and an int n, return a new string where the char at index n has been removed. The value of n will be a valid index of a char in the original string (i.e. n will be in the range 0..len(str)-1 inclusive).
def missing_char(str, n):
  a=str[:n]
  b=str[n+1:]
  return a+b


# Given a string, return a new string where the first and last chars have been exchanged.
  def front_back(str):
   if len(str)<=1:
    return str
    
   return str[-1]+str[1:-1]+str[0]