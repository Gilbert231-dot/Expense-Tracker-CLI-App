import json
import argparse
from datetime import datetime


   
filename = "expense.json"

try:
    with open(filename, "r", encoding='utf-8') as f:
        Personal_expenses = json.load(f)
except FileNotFoundError:
    Personal_expenses = []



# Add the describtion and the amount of the expense.
def add(args):

    # Load the expenses saved
    try:
        with open(filename, "r", encoding='utf-8') as f:
            Personal_expenses = json.load(f)
    except FileNotFoundError:
        Personal_expenses =[]

    # Get the description , amount and time
    time = datetime.now().strftime("%d %B %Y, %H:%M")
    Description = args.description
    Amount = args.amount

    # Get the ID for the dictionary created with the description, amount and time
    count = 1
    for i in Personal_expenses:  
        count += 1

    expense_info = {
                "id" : count,
                "description" : Description,
                "amount" : Amount,
                "CreatedAt" : time,
                "UpdatedAt" : time 
            }
    # Add the dictionary to the expense list (Personal_expenses)
    Personal_expenses.append(expense_info)
    
    # Write the expense list (Personal_expenses) to 'filename'. 
    with open(filename, "w", encoding='utf-8') as f:
        json.dump(Personal_expenses, f, indent=2)

    print("\n")
    print("Expense Added:👇")    
    print("ID   Description   Amount       CreatedAt                UpdateAt")
    print(f"{count}    {args.description}       ${args.amount}         {time}     {time}")

   




# Update the expense saved by providing the ID and the new description and the new amount
def update(args):
    
    # Load expenses saved
    try:
        with open(filename, "r", encoding='utf-8') as f:
            Personal_expenses = json.load(f)
    except FileNotFoundError:
        Personal_expenses = []

    # Get the ID, new description and new amount
    get_id = Personal_expenses[(int(args.id)-1)]
    get_description = args.description
    get_amount = args.amount

    # New date
    get_updatedAt = datetime.now().strftime("%d %B %Y, %H:%M")

    # Update the description, amount and time based on the ID provided.
    get_id["description"] = get_description
    get_id["amount"] = get_amount
    get_id["UpdatedAt"] = get_updatedAt

    # Write the expense list (Personal_expense) to 'filename'.
    with open(filename, "w", encoding='utf-8') as f:
        json.dump(Personal_expenses, f, indent=2)
    
    print('\n')
    print("Expense Updated:👇")    
    print("ID   Description   Amount       UpdatedAt")
    print(f"{args.id}    {get_description}      ${get_amount}          {get_updatedAt}")

    



# Delete an expense from the expense list (Personal_expense)
def delete(args):
   
        # Load expenses saved
    try:
        with open(filename, "r", encoding='utf-8') as f:
            Personal_expenses = json.load(f)
    except FileNotFoundError:
        Personal_expenses = []

    # Get the ID of the expense you want to delete.
    expense_id = Personal_expenses[int(args.id)-1]
    Personal_expenses.remove(expense_id)

    # Reset the count of the IDs in the dictionaries of the expense list (Personal_expenses)
    count = 1
    for i in Personal_expenses:
        i["id"] = count
        count += 1

    # Write the changes which are now in the expense list (Personal_expenses) to filename.
    with open(filename, "w", encoding='utf-8') as f:
        json.dump(Personal_expenses, f, indent=2)

    print('\n')
    print("Expense Deleted:👇")    
    print("ID   Description   Amount       UpdatedAt")
    print(f"{expense_id["id"]}    {expense_id["description"]}      ${expense_id["amount"]}          {expense_id["UpdatedAt"]}")




# Show me all the expenses I saved
def view(args):

    print("Expenses:👇")    
    print("ID   Description   Amount       CreatedAt            UpdateAt")

    # Show me the expenses in a somewhat readable way.
    for dictionary in Personal_expenses:
        print(f"{dictionary["id"]}   {dictionary["description"]}       ${dictionary["amount"]}         {dictionary["CreatedAt"]}    {dictionary["UpdatedAt"]}")
        print('='*80)

    
        

# Show me the total amount of all the expenses in the expense list.
def summary(args):

    # Get the amount of each expense in the expense list and add them all
    count = 0
    for i in Personal_expenses:
        count += int(i["amount"])
    print(f"Total expenses: ${count}")    

    
# Get the total of the expenses in the expense list when you enter the 'month' you want to see the expense of.
def month_summary(args):

    # Get the 'UpdatedAt date and check the list to see if the 'month' provided by the user is the same.
    count = 0
    month = args.month.capitalize()
    for i in Personal_expenses:
        if i["UpdatedAt"].split(" ")[1] == month:
            count += int(i["amount"])
            found = True
    if found:
        print(f"Total expense for the month {month}: ${count}") 
    else: 
        print(f"Please sorry, There are no expenses in the month {month}")
        
    


# Create a Command-Line Interface using 'sys.argv'
def main():
    parser = argparse.ArgumentParser(description='Expense Tracker')
    subparsers = parser.add_subparsers(dest='command' , help='Commands')

    # Add command
    parser_add = subparsers.add_parser('add', help='Add a new expense')
    parser_add.add_argument('description', help='Expense description')
    parser_add.add_argument('amount',type=int, help='Expense amount')

    # Update command
    parser_update = subparsers.add_parser('update', help='Update an expense')
    parser_update.add_argument('id', type=int, help='Expense ID')
    parser_update.add_argument('description', help='New description')
    parser_update.add_argument('amount', type=int, help='New amount')

    # Delete command
    parser_delete = subparsers.add_parser('delete', help='Delete an expense')
    parser_delete.add_argument('id', type=int, help='Expense ID to delete')

    # View command
    parser_view = subparsers.add_parser('view', help='View all expenses')

    # Summary command
    parser_summary = subparsers.add_parser('summary', help='View total expenses')

    # Month summary command
    parser_month = subparsers.add_parser('month', help='Vew expenses for a month')
    parser_month.add_argument('month', help='Month name (e.g., January)')
    
    args = parser.parse_args()
    
    if args.command == 'add':
        add(args)
    elif args.command == 'update':
        update(args)
    elif args.command == 'delete':
        delete(args)
    elif args.command == 'view':
        view(args)
    elif args.command == 'summary':
        summary(args)
    elif args.command == 'month':
        month_summary(args)
    else:
        print(f"{args.command} does not correspond with any command. Sorry.")
  


if __name__ == "__main__":
    main()