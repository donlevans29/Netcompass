greeting = """NetCompass helps you shift your thinking away from expenes to networth and passive cashflow.
Let's get started! "what you focus on expands" - T. Harv Eker
"""
banner = """
  _   _      _    _____                                    
 | \ | |    | |  / ____|                                   
 |  \| | ___| |_| |     ___  _ __ ___  _ __   __ _ ___ ___ 
 | . ` |/ _ \ __| |    / _ \| '_ ` _ \| '_ \ / _` / __/ __|
 | |\  |  __/ |_| |___| (_) | | | | | | |_) | (_| \__ \__
 |_| \_|\___|\__|\_____\___/|_| |_| |_| .__/ \__,_|___/___/
                                      |_|                                                                                                                                                                                                                                                                        
"""
# how I use this aci art https://patorjk.com/software/taag/

print(banner)
print(greeting)

expenses = []
income = []
net_worth = 0

#income
prompt = "Enter all your income sources. enter -1 to stop"
print(prompt)
income.append(int(input("Lets Start with Highest Income:")))
while income[-1] != -1:
    income.append(int(input("Any more? :")))
income.pop()  # removes the -1 from the list
income.sort()

#Expense
prompt = "Enter Rough estimates for your expenses. enter -1 to stop"
print(prompt)
expenses.append(int(input("What is your next expense total:")))
while expenses[-1] != -1:
    expenses.append(int(input("Any more? :")))
expenses.pop()  # removes the -1 from the list
expenses.sort()

#debt
def display_cash_flow():
    global cash_flow
    cash_flow = sum(income) - sum(expenses)
    print(f"Your current cash flow is: ${cash_flow} per month")
display_cash_flow()

print(f"Your total income is: ${sum(income)}")
print(f"Your total expenses is: ${sum(expenses)}")
print(f"Your highest income is: ${max(income)}")
print(f"Your highest expense is: ${max(expenses)}")
print(f"Your lowest income is: ${min(income)}")
print(f"Your lowest expense is: ${min(expenses)}")
# compare according to these stats https://dqydj.com/income-percentile-calculator/
print(f"According to the average person in the US, your income is higher than {round((sum(income)/71700)*100,2)}% of people in the US")
# upload a spreadsheet to enter assets and liabilities
# upload a spreadsheet to calculate expenses/income lists
# use that information to compare your income to income percentile stats
# add a main screen to choose what to do
