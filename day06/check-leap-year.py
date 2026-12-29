#2. is_leap(year) function with operator

def is_leap(year):
  return True if year % 4 == 0 and (year % 400 == 0 or year % 100 != 0) else False

print(is_leap(1900), is_leap(2000), is_leap(2024), is_leap(2100))