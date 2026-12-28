import random
options=["rock","paper","scissors"]
computer = random.choice(options)
print("computer picks",computer)
beats={"rock":"scissors",
       "paper":"rock",
       "scissors":"paper"}
you=input("your move:").lower()
if you == computer:
  print("draw!")
elif beats[you] == computer:
  print("you win!")
else:
  print("you lose!")