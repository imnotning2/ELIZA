import re
print("ELIZA: Hello! How can I help you today?")
while True:
   user = input("You: ")
   if re.search(r"i am stressed", user, re.IGNORECASE):
       print("ELIZA: WHY DO YOU THINK YOU ARE STRESSED?")
   elif re.search(r"always", user, re.IGNORECASE):
       print("ELIZA: CAN YOU THINK OF A SPECIFIC EXAMPLE?")
   elif re.search(r"\ball\b", user, re.IGNORECASE):
       print("ELIZA: IN WHAT WAY?")
   elif re.search(r"i want", user, re.IGNORECASE):
       print("ELIZA: PLEASE TELL ME MORE.")
   elif re.search(r"bye", user, re.IGNORECASE):
       print("ELIZA: GOODBYE!")
       break
   else:
       print("ELIZA: PLEASE TELL ME MORE.")