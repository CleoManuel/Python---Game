# ISLAND SURVIVAL ADVENTURE
print("ISLAND SURVIVAL ADVENTURE")
name = input("Enter your name: ")
print("Welcome,", name)
print("\nYou woke up on a deserted island.")
print("Choose your action carefully.")
print("1 - Explore the forest")
print("2 - Search the beach")
choice = input("Choose 1 or 2: ")

if choice == "1":
    print("\nYou found wild animals!")
    action = input("Fight or Run? ").lower()
    if action == "fight":
        print("You were too weak. GAME OVER")
    else:
        print("You escaped and found food. YOU SURVIVED")
        
elif choice == "2":
    print("\nYou found a broken radio.")
    action = input("Fix or Ignore? ").lower()
    if action == "fix":
        print("You called rescue. YOU WIN")
    else:
        print("You stayed too long and got stuck. GAME OVER")
        
else:
print("Invalid choice. You stumbled around and got lost!")