# CountryClub Expense Tracker v0.1
# (C) 2025 CountryClub, a division of AutoCountry
# Programmed by Asael Polanco
# DO NOT DISTRIBUTE

expenses = [] # Please store them dictionaries please.

def add_expense():
    try:
        description = input("Please enter your expense desc.:").strip()
        amount = float(input("Please enter your amount..."))
        category = input("Please enter what category you want (e.g. pets, travel, etc.)").strip().lower()
        expenses.append({
            "description":description,
            "amount":amount,
            "category":category
        })
        print("Alright! Your expense has been successfully added!")
    except ValueError:
        print("Sorry, your amount has been invalid. Please try again.")

def view_expenses():
    if not expenses:
        print ("Try recording your expenses. They're not recorded yet!")
        return
    print("\n These are all of your expenses:")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}.{expense['description']}-${expense['amount']}({expense['category']})")
    print()

def total_by_category():
    totals={}
    for expense in expenses:
        cat=expense["category"]
        totals[cat]=totals.get(cat,0)+expense["amount"]
    print("\n This is your total by category and/or genre:")
    for cat, total in totals.items():
        print(f"{cat.capitalize()}: $(total:.2f)")
    print()

def about_program():
    print ("CountryClub Expense Tracker")
    print ("Version: 0.1")
    print ("(C) CountryClub, A Division of AutoCountry. All Rights Reserved. Do Not Distribute!")
    print ("Programmed by Asael Polanco for AutoCountry")

def main():
    while True:
        print ("[WELCOME TO THE COUNTRYCLUB EXPENSE TRACKER.] Use a key to navigate.")
        print ("1. Add an Expense")
        print ("2. My Expenses")
        print ("3. Categories")
        print ("4. About Program")
        print ("5. Exit Program")

if choice == "1": # pyright: ignore[reportUndefinedVariable]
    add_expense()
elif choice == "2": # pyright: ignore[reportUndefinedVariable]
    view_expenses()
elif choice == "3": # pyright: ignore[reportUndefinedVariable]
    total_by_category()
elif choice == "4": # pyright: ignore[reportUndefinedVariable]
    about_program()
elif choice == "5": # pyright: ignore[reportUndefinedVariable]
    print("Thank you for using CountryClub Expense Tracker. Have a nice day!")
else:
    print("Error: This is not an actual feature. Please select another key.")
main() 