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

def view_by_category():
    """Display expenses grouped by category"""
    if not expenses:
        print("\n📭 No expenses recorded yet!")
        return
    
    # Group expenses by category
    categories = {}
    for exp in expenses:
        cat = exp['category']
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(exp)
    
    print("\n" + "=" * 60)
    print("📂 EXPENSES BY CATEGORY")
    print("=" * 60)
    
    for category, items in categories.items():
        cat_total = sum(item['amount'] for item in items)
        print(f"\n🏷️  {category.upper()} - Total: ₹{cat_total}")
        print("-" * 60)
        for item in items:
            print(f"   ₹{item['amount']:<10} | {item['description']}")
    
    print("=" * 60)

def get_category_summary():
    """Show spending summary by category"""
    if not expenses:
        print("\n📭 No expenses to summarize!")
        return
    
    categories = {}
    for exp in expenses:
        cat = exp['category']
        categories[cat] = categories.get(cat, 0) + exp['amount']
    
    print("\n" + "=" * 50)
    print("📊 CATEGORY SPENDING SUMMARY")
    print("=" * 50)
    
    total = sum(categories.values())
    
    for category, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        percentage = (amount / total) * 100 if total > 0 else 0
        print(f"{category:<15} | ₹{amount:<10.2f} | {percentage:>5.1f}%")
    
    print("=" * 50)
    print(f"{'TOTAL':<15} | ₹{total:<10.2f} | 100.0%")
    print("=" * 50)

def delete_expense():
    """Delete an expense by index"""
    if not expenses:
        print("\n📭 No expenses to delete!")
        return
    
    view_all_expenses()
    try:
        index = int(input("\nEnter expense number to delete: ")) - 1
        if 0 <= index < len(expenses):
            deleted = expenses.pop(index)
            print(f"✅ Deleted: ₹{deleted['amount']} - {deleted['description']}")
        else:
            print("❌ Invalid expense number!")
    except ValueError:
        print("❌ Please enter a valid number!")

def main():
    """Main function to run expense tracker"""
    print("=" * 50)
    print("   💸 EXPENSE TRACKER - TEAM PROJECT")
    print("=" * 50)
    
    while True:
        print("\n📊 Menu:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View by Category")
        print("4. Category Summary")
        print("5. Delete Expense")
        print("6. View Total")
        print("7. Exit")
        
        choice = input("\nEnter choice (1-7): ")
        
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
            view_by_category()
        
        elif choice == '4':
            get_category_summary()
        
        elif choice == '5':
            delete_expense()
        
        elif choice == '6':
            total = get_total()
            print(f"\n💰 Total Expenses: ₹{total}")
        
        elif choice == '7':
            print("\n👋 Thank you for using Expense Tracker!")
            break
        
        else:
            print("❌ Invalid choice! Please select 1-7.")

if __name__ == "__main__":
    main()