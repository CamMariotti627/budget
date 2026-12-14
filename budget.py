# Monthly Budget Calculator: collects income and expenses, then shows summary.

def get_number(prompt):
    """Keep asking until user enters number 0 or higher."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Please enter 0 or higher.")
            else:
                return value
        except ValueError:
            print("Please enter a number like 1250 or 89.99.")

name = input("Your name: ").strip() or "Friend"
income = get_number("Monthly income: $")
count = int(get_number("How many expenses? "))


# Expenses loop and summary

expenses = []
for i in range(1, count + 1):
    label = input(f"Expense {i} name: ").strip() or f"Expense {i}"
    amount = get_number(f"{label} amount: $")
    expenses.append((label, amount))

total = sum(amount for _, amount in expenses)
left_over = income - total

print(f"\nBudget Summary for {name}")
print("-" * 32)
for label, amount in expenses:
    print(f"{label:<18} ${amount:>11,.2f}")
print("-" * 32)
print(f"{'Total expenses':<18} ${total:>11,.2f}")
print(f"{'Income':<18} ${income:>11,.2f}")

left_over = round(left_over, 2)

if left_over > 0:
    print(f"\nSurplus: ${left_over:,.2f} left this month. Nice work!")
elif left_over == 0:
    print("\nBreak even: every dollar is accounted for.")
else:
    print(f"\nDeficit: ${-left_over:,.2f} over budget this month.") 


# Reflection: My experience installing Python was incredibly smooth.  I had already installed Python a long time ago when I first started at school, because I had heard that the syntax was easy and incorrectly assumed that it would make the entire process easier to learn as well, but without the background knowledge of how coding languages work and an understanding of aspects like loops, arrays, variables, functions etc.  my original attempt to learn fell flat in contrast to this time.  The only real issue I faced while configuring Python in VS Code was the need to change PowerShell's execution policy before it would let me access the virtual environment.  I really enjoy working in this language, however.  The abbreviated syntax is far more intuitive than something like C Sharp or JavaScript was when we learned them.  What was really interesting was the differences between Python and Go, namely the lack of types, the indentation differences, and the returns from `input()` where Python returns a whole line, and Go's word-by-word `scan`. I was initially confused by the `>11,.2f` format spec, but once I was able to compare it to a similar format spec in C Sharp like {amount,11:N2}, it was easier to understand.  The main challenges I faced were simple syntax errors like a mixup in `total` vs `income` in my summary output.  And I didn't like the final result of my original conditional printing the same result for a break even scenario vs. a surplus, considering how often I've been in that scenario lately, I know quite intimately how different they are in reality, so I created an `elif` conditional to account for the possibility.  Overall I really like Python, but I think I might have enjoyed Go a little more.  I plan to focus heavily on learning & using Python in my independent study time because of its usefulness and overlap with my new career. 