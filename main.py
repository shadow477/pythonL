# len in range, for loops (smth in range of smth) enumerate(starts at 1 )  strip(no spaces an) split(splits each word) 
# isdgit(checks if its digit) random.randint(random number in range
# lower/upper(makes it lowercase and upper mkae it upper case)
# with open(file name, method of opening(a,r, w) read write and append, all operator 

import random
import sys
import os
import weatherApp
import scrapper
sys.path.append(os.path.expanduser('~/Downloads/project'))


# Constants for the casino game
MAX_LINES = 3
MAX_BET = 1000
MIN_BET = 1
ROWS = 3
COLS = 3
number = random.randint(1, 100)

api_key = "5c86f2c3b3a956febbb9a9a06a7f3a71"

# Available projects
projectNum = ["casino","random","calc","todo","convert","contact","weather","scraper"]

# Symbols and their values for the casino game
symbolCount = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

symbolValue = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2
}

rates = {
        "USD": 1.0,
        "EUR": 0.85,
        "JPY": 110.0,
        "GBP": 0.75
}





# Casino game functions
def check_winnings(columns, lines, bet, values):
    winnings = 0
    winnings_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings += values[symbol] * bet
            winnings_lines.append(line + 1)
    
    return winnings, winnings_lines

def get_slot_machine_spin(rows, cols, symbols):
    all_symbol = []
    for symbol, count in symbols.items():
        for _ in range(count):
            all_symbol.append(symbol)
    
    columns = []
    for _ in range(cols):
        column = []
        current_symbols = all_symbol[:]
        for _ in range(rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)
        columns.append(column)
    
    return columns

def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i, column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row], end=" | ")
            else:
                print(column[row], end="")
        print()

def deposit():
    while True:
        amount = input("What would you like to deposit? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a number.")
    return amount

def get_number_of_lines():
    while True:
        lines = input(f"Enter the number of lines to bet on (1-{MAX_LINES}): ")
        if lines.isdigit():
            lines = int(lines)
            if 1 <= lines <= MAX_LINES:
                break
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a number.")
    return lines

def get_bet():
    while True:
        amount = input(f"What would you like to bet on each line? $")
        if amount.isdigit():
            amount = int(amount)
            if MIN_BET <= amount <= MAX_BET:
                break
            else:
                print(f"Amount must be between ${MIN_BET} and ${MAX_BET}.")
        else:
            print("Please enter a number.")
    return amount

def spin(balance):
    if balance != '0':
        lines = get_number_of_lines()
        while True:
            bet = get_bet()
            total_bet = bet * lines

            if total_bet > balance:
                print(f"You do not have enough to bet that amount. Your current balance is ${balance}")
            else:
                break
        print(f"You are betting ${bet} on {lines} lines. Total bet is ${total_bet}.")
        
        slots = get_slot_machine_spin(ROWS, COLS, symbolCount)
        print_slot_machine(slots)
        
        winnings, winning_lines = check_winnings(slots, lines, bet, symbolValue)
        print(f"You won ${winnings}.")
        print("You won on lines:", *winning_lines)
        return winnings - total_bet

# Main function to handle the project menu
def main():
    while True:                                                                                                                                                                                                                                          
        project = input("What project to open? [PRESS Q TO QUIT] ").lower()
        if project == "q":
            print("Exiting the program.")
            break
        elif project in projectNum:
            if project == "casino":
                casino()
            if project == "random":
                randomNumber()
            if project == "calc":
                calculator()
            if project == "todo":
                toDo()
            if project=="convert":
                currency()
            if project=="contact":
                contact_book()
            if project=="weather":
                weatherApp.weather()
            if project=="scraper":
                scrapper.user()
        else:
            print("Please enter an existing project!")

# Casino game wrapper function
def casino():
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}")
        answer = input("Press enter to spin (q to quit): ")
        if answer == "q" and balance > 0:
            break
        balance += spin(balance)
        
def randomNumber(): 
    attempt = 0
    while True: 
        False 
        guess = input("Pick a number. ")
        if guess.isdigit:
            guess = int(guess)
            attempt =+1
            if guess==number:
                print(f"Your guess was right! It took you {attempt} attempts!")
                x = input("Do you want to play again? Y or N? ")
                if x== "Y":
                    True
                else:
                    break
            elif guess > number:
                print("To high!")
            elif guess < number:
                print("To low!")
        else: 
            print("Write a numeber!")
    
def add(x,y): 
    return x+y 

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Cannot divide by zero"
    return x / y

def calculator():
    print("Simple calculator!")
    x = float(input("Enter your first number. "))
    y = float(input("Enter you second number. "))
    operation = input("Choose operation (+, -, *, /): ")
    if operation =="+":
        print(f"The answer is {add(x,y)}")
    elif operation == "-":
        print(f"The result is {subtract(x,y)}")
    elif operation == "/":
        print(f"The result is {divide(x,y)}")
    elif operation =="*":
        print(f"The resuslt is {multiply(x,y)}")
    else:
        print("Invalid operation!")
        
def toDo(): 
    tasks = []
    while True:
        print("\nTo do list menu:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")
        
        choice = input("Option: ")
        if choice == "1":
            task = input("Enter task: ")
            tasks.append(task)
            print(f"Task '{task}' added.")
        elif choice == "2": 
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, 1):
                print(f"{index}, {task}")
        elif choice == "3":
            task_num = input("Which task number would you like to remove? Press Q to go back.")
            if task_num.isdigit(): 
                task_num = int(task_num)
                task_num = task_num - 1
                if 0 <= task_num < len(tasks):   # checks if its between the numbers of 0 and the lenght of tasks len
                    removed = tasks.pop(task_num)  # pop is when you want to remove something from a list
                    print(f"Removed task: {removed}")
            else: 
                print("Please enter a nunber. ")
        elif choice == "4":
            break
        else:
            print("Please enter a number. ")

def currency():
    while True:
        amount = input("Enter the amount(Q to quit): ")
        if amount.isdigit():
            amount = float(amount)
            from_currency = input("Convert from (USD, EUR, JPY, GBP): ").upper()
            to_currency = input("Convert to (USD, EUR, JPY, GBP): ").upper()
            if from_currency in rates and to_currency in rates:
                converted  = amount * rates[to_currency]/rates[from_currency]
                print(f"{amount} {from_currency} is {converted:.2f} {to_currency}")
        elif amount == "q":
            break
        else:
            print("Invalid currency code.")
            
def Addcontact(): 
    with open("text.txt", "a") as file: 
        name = input("Enter name: ")
        phone = input("Enter phone Numbe : ")
        file.write(f"{name}, {phone}\n")
        print(f"Contact {name} added.")

def viewContact(): 
    with open("text.txt", "r") as file: 
        print("\nContacts: ")
        for line in file:
            name, phone = line.strip().split(", ")
            print(f"{name}: {phone}")

def contact_book():
    while True:
        print("\nContact Book Menu")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Clear")
        print("4. Exist")

        choice = input("Choose an option: ")

        if choice == "1":
            Addcontact()
        elif choice == "2":
            viewContact()
        elif choice == "4":
            break
        elif choice == "3":
            with open("text.txt", "w") as file:
                file.truncate(0)  # This will clear the contents of the file
            print("All contacts have been cleared.")
        else:
            print("Invalid choice. Try again.")

    
main()