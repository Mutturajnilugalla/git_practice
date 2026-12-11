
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


#    Given a non-empty string like "Code" return a string like "CCoCodCode".

def string_splosion(str):
  result=''
  for i in range(len(str)):
    result+=str[:i+1]
  return result



# Given an array of ints, return True if one of the first 4 elements in the array is a 9. The array length may be less than 4.
def array_front9(nums):
  end=len(nums)
  if end>4:
    end=4
    
  for i in range(end):
    if nums[i]==9:
      return True
  return False


# Given an array of ints, return True if the sequence of numbers 1, 2, 3 appears in the array somewhere.
def array123(nums):
  for i in range(len(nums)-2):
    if nums[i]==1 and nums[i+1]==2 and nums[i+2]==3:
      return True
  return False



# Given 2 strings, a and b, return the number of the positions where they contain the same length 2 substring. So "xxcaazz" and "xxbaaz" yields 3, since the "xx", "aa", and "az" substrings appear in the same place in both strings.
def string_match(a, b):
  count = 0

  for i in range(len(a)-1):
      if a[i:i+2] == b[i:i+2]:
          count += 1
          
  return count
