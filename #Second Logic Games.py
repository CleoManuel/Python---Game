# NUMBER DODGE GAME
print("NUMBER DODGE GAME")
print("Avoid the dangerous number 7!\n")
score = 0

# ROUND 1
print("Pick a number from 1 to 10")
num = input("Enter number: ")
if num == "7":
    print("Boom! You hit the danger number.")
    print("GAME OVER")
else:
    print("Safe!")
    score += 1
    print("\nNext round!")
    
 
   # ROUND 2
    print("Pick another number from 1 to 10")
    num = input("Enter number: ")
    if num == "7":
        print("Boom! GAME OVER")
    else:
        print("Safe again!")
        score += 1

print("\nFinal score:", score)