import csv
import os

# --- Configuration ---
FILE_NAME = 'expenses.csv'
FIELDNAMES = ['id', 'amount', 'category']

# --- Level 3: File Handling ---
def load_expenses():
    """Load expenses from the CSV file when the program starts."""
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert string data back to appropriate types
                expenses.append({
                    'id': int(row['id']),
                    'amount': float(row['amount']),
                    'category': row['category']
                })
    return expenses

def save_expenses(expenses):
    """Save current expenses to the CSV file."""
    with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(expenses)

# --- Level 1: Basic Features ---
def add_expense(expenses):
    """Add a new expense with amount and category."""
    print("\n--- Add New Expense ---")
    while True:
        try:
            amount = float(input("Enter amount: $"))
            if amount < 0:
                print("Amount cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a numerical value.")
            
    category = input("Enter category (e.g., Food, Travel, Utilities): ").strip().title()
    
    # Generate a simple ID based on the highest existing ID
    new_id = 1 if not expenses else max(exp['id'] for exp in expenses) + 1
    
    expense = {
        'id': new_id,
        'amount': amount,
        'category': category
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"✅ Added: ${amount:.2f} in '{category}'.")

def show_expenses(expenses):
    """Display all expenses in a formatted list."""
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
        
    print(f"{'ID':<5} | {'Category':<15} | {'Amount':<10}")
    print("-" * 35)
    for exp in expenses:
        print(f"{exp['id']:<5} | {exp['category']:<15} | ${exp['amount']:<10.2f}")

# --- Level 2: Data Analysis ---
def show_totals(expenses):
    """Show total expenses and category-wise totals."""
    print("\n--- Expense Summary ---")
    if not expenses:
        print("No expenses to summarize.")
        return

    total_expense = sum(exp['amount'] for exp in expenses)
    print(f"💰 Total Expenses: ${total_expense:.2f}\n")
    
    print("Category-wise Breakdown:")
    category_totals = {}
    for exp in expenses:
        cat = exp['category']
        category_totals[cat] = category_totals.get(cat, 0) + exp['amount']
        
    for cat, total in category_totals.items():
        print(f"  - {cat}: ${total:.2f}")

# --- Level 4: Advanced Features ---
def delete_expense(expenses):
    """Delete an expense by its ID."""
    show_expenses(expenses)
    if not expenses:
        return
        
    try:
        del_id = int(input("\nEnter the ID of the expense to delete: "))
        for i, exp in enumerate(expenses):
            if exp['id'] == del_id:
                deleted_exp = expenses.pop(i)
                save_expenses(expenses)
                print(f"✅ Deleted expense ID {del_id} (${deleted_exp['amount']} for {deleted_exp['category']}).")
                return
        print("❌ No expense found with that ID.")
    except ValueError:
        print("❌ Invalid input! Please enter a valid numerical ID.")

def filter_by_category(expenses):
    """Show expenses filtered by a specific category."""
    if not expenses:
        print("\nNo expenses to filter.")
        return
        
    # Show available categories first
    categories = set(exp['category'] for exp in expenses)
    print(f"\nAvailable Categories: {', '.join(categories)}")
    
    search_cat = input("Enter category to filter by: ").strip().title()
    filtered = [exp for exp in expenses if exp['category'] == search_cat]
    
    print(f"\n--- Expenses for '{search_cat}' ---")
    if not filtered:
        print(f"No expenses found for '{search_cat}'.")
    else:
        print(f"{'ID':<5} | {'Category':<15} | {'Amount':<10}")
        print("-" * 35)
        for exp in filtered:
            print(f"{exp['id']:<5} | {exp['category']:<15} | ${exp['amount']:<10.2f}")

def show_highest_expense(expenses):
    """Find and display the highest single expense."""
    print("\n--- Highest Expense ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
        
    # Use max() with a key function to find the dict with the highest 'amount'
    highest = max(expenses, key=lambda x: x['amount'])
    print(f"🏆 Highest Expense: ${highest['amount']:.2f} spent on '{highest['category']}' (ID: {highest['id']})")

# --- Main Program Loop ---
def main():
    """Main menu to run the Expense Tracker."""
    expenses = load_expenses()
    
    while True:
        print("\n" + "="*30)
        print("📊 EXPENSE TRACKER MENU")
        print("="*30)
        print("1. Add Expense")
        print("2. Show All Expenses")
        print("3. Show Totals & Breakdown")
        print("4. Delete an Expense")
        print("5. Filter by Category")
        print("6. Show Highest Expense")
        print("7. Exit")
        
        choice = input("\nChoose an option (1-7): ").strip()
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            show_expenses(expenses)
        elif choice == '3':
            show_totals(expenses)
        elif choice == '4':
            delete_expense(expenses)
        elif choice == '5':
            filter_by_category(expenses)
        elif choice == '6':
            show_highest_expense(expenses)
        elif choice == '7':
            print("💾 Saving data...")
            save_expenses(expenses) # Final save just in case
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please select a number from 1 to 7.")

if __name__ == "__main__":
    main()
