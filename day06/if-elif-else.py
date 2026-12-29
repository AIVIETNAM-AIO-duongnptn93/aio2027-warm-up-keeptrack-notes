#1. classify_ph(ph) 
def classify_ph(ph):
  '''
  with logic if-elif-else 
  '''
  
  if ph > 7:
    print("Alkaline")
  elif ph < 7:
    print("Acid")
  else:
    print("Neutral")

ph = 5
check_ph = classify_ph(ph)
check_ph 



