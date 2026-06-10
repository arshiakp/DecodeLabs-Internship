total = 0

print("Expense Tracker")
print("Enter 'done' to finish..")

while True:
    user_input = input("Enter expense : ")

    if user_input == "done":
        break

    try:
        new_expense = int(user_input)
        total += new_expense
        print(f"Added! Current Total: {total}")
    except ValueError:
        print("Invalid data")

print(f"\nFinal Total: {total}")