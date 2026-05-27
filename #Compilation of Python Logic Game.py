#Compilation of Python Logic Game


print("GUESS THE ANIMAL CHALLENGE")
print("You will be given clues. Try to guess the animal correctly.")
print("You have 3 chances per animal.\n")
score = 0

# ANIMAL 1 - LION
print("ANIMAL 1 CLUES:")
print("1. I am the king of the jungle.")
print("2. I have a loud roar.")
print("3. I am a big cat.")
attempts = 3
while attempts > 0:
    answer = input("Your guess: ").lower()
    if answer == "lion":
        print("Correct!")
        score += 1
        break
    else:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)

# ANIMAL 2 - CHEETAH
print("\nANIMAL 2 CLUES:")
print("1. I am the fastest land animal.")
print("2. I have black spots.")
print("3. I look like a big cat.")
attempts = 3
while attempts > 0:
    answer = input("Your guess: ").lower()
    if answer == "cheetah":
        print("Correct!")
        score += 1
        break
    else:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)

# ANIMAL 3 - WHALE
print("\nANIMAL 3 CLUES:")
print("1. I live in water.")
print("2. I am very big.")
print("3. I am a mammal, not a fish.")
attempts = 3
while attempts > 0:
    answer = input("Your guess: ").lower()
    if answer == "whale":
        print("Correct!")
        score += 1
        break
    else:
        attempts -= 1
        print("Wrong! Attempts left:", attempts)

# END GAME SCORING
print("\nFinal Score:", score)
if score == 3:
    print("Perfect! You are an animal expert.")
elif score == 2:
    print("Good job!")
else:
print("Try again and improve!")