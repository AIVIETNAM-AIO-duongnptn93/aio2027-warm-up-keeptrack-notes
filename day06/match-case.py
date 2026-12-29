#3. day_type(day) function with match-case

def day_type(day):
  match day:
    case [1|2|3|4|5]:
      return "weekday"
    case[6|7]:
      return "weekend"
    case _:
      return "invalid"
day = 10
is_daytype = day_type(day)
is_daytype