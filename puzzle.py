import random

print("🧩 Number Puzzle Game")
print("----------------------")

# generate numbers
a = random.randint(1, 10)
b = random.randint(1, 10)

# hidden rule
result = a * 2 + b

print(f"Puzzle: ({a} × 2) + {b} = ?")

answer = int(input("Your answer: "))

if answer == result:
    print("✔ Correct! You solved the puzzle! 🎉")
else:
    print("✘ Wrong! The correct answer is:", result)
