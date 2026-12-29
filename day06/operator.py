#1. classify_ph(ph) 
def classify_ph(ph):
  '''with logic toán tử 3 ngôi'''

  return "Acid" if ph < 7 else "Alkaline" if ph > 7 else "Neutral"

ph = 15
check_ph = classify_ph(ph)
check_ph 