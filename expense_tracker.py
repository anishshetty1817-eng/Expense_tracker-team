# Expense Tracker - Team Project
# Track your daily expenses by category

expenses = []

def add_expense(amount, category, description):
    """Add a new expense to the tracker"""
    expense = {
        'amount': amount,
        'category': category,
        'description': description
    }
    expenses.append(expense)
    print(f"✅ Expense added: ₹{amount} for {category}")

def view_all_expenses():
    """Display all expenses"""
    if not expenses:
        print("\n📭 No expenses recorded yet!")
        return
    
    print("\n" + "=" * 60)
    print("💰 ALL EXPENSES")
    print("=" * 60)
    total = 0
    for i, exp in enumerate(expenses, 1):
        print(f"{i}. ₹{exp['amount']:<10} | {exp['category']:<15} | {exp['description']}")
        total += exp['amount']
    print("=" * 60)
    print(f"Total Spent: ₹{total}")
    print("=" * 60)

def get_total():
    """Calculate total expenses"""
    total = sum(exp['amount'] for exp in expenses)
    return total

def main():
    """Main function to run expense tracker"""
    print("=" * 50)
    print("   💸 EXPENSE TRACKER - TEAM PROJECT")
    print("=" * 50)
    
    while True:
        print("\n📊 Menu:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total")
        print("4. Exit")
     
        choice = input("\nEnter choice (1-4): ")
        
        if choice == '1':
            try:
                amount = float(input("Enter amount (₹): "))
                category = input("Enter category (Food/Transport/Shopping/Other): ")
                description = input("Enter description: ")
                add_expense(amount, category, description)
            except ValueError:
                print("❌ Invalid amount! Please enter a number.")
        
        elif choice == '2':
            view_all_expenses()
        
        elif choice == '3':
            total = get_total()
            print(f"\n💰 Total Expenses: ₹{total}")
        
        elif choice == '4':
            print("\n👋 Thank you for using Expense Tracker!")
            break
        
        else:
            print("❌ Invalid choice! Please select 1-4.")

if __name__ == "__main__":
    main()