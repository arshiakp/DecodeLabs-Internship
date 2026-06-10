score = 0

print("Welcome to the General Knowledge Quiz!")
print("Answer the following 3 questions.\n")

answer1 = input("Q1: What is the capital of France? ")
answer1 = answer1.strip().lower()

if answer1 == "paris":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong! The answer is Paris.\n")

answer2 = input("Q2: Which planet is known as the Red Planet? ")
answer2 = answer2.strip().lower()

if answer2 == "mars":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong! The answer is Mars.\n")

answer3 = input("Q3: How many continents are there on Earth? ")
answer3 = answer3.strip().lower()

if answer3 == "7" or answer3 == "seven":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong! The answer is 7.\n")

print(f"Quiz Over! Your final score is {score}/3")