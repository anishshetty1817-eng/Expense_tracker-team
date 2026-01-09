# Expense Tracker - Team Project
# Enhanced with data persistence and improved features

import json
import os
from datetime import datetime

DATA_FILE = "expenses_data.json"
expenses = []

def load_expenses():
    """Load expenses from file"""
    global expenses
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as file:
                expenses = json.load(file)
            print(f"✅ Loaded {len(expenses)} expenses from file")
        except Exception as e:
            print(f"⚠️  Could not load data: {e}")
            expenses = []
    else:
        expenses = []

def save_expenses():
    """Save expenses to file"""
    try:
        with open(DATA_FILE, 'w') as file:
            json.dump(expenses, file, indent=2)
        print("💾 Data saved successfully!")
    except Exception as e:
        print(f"❌ Could not save data: {e}")

def add_expense(amount, category, description):
    """Add a new expense to the tracker"""
    expense = {
        'amount': amount,
        'category': category,
        'description': description,
        'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    expenses.append(expense)
    save_expenses()
    print(f"✅ Expense added: ₹{amount} for {category}")

def view_all_expenses():
    """Display all expenses"""
    if not expenses:
        print("\n📭 No expenses recorded yet!")
        return
    
    print("\n" + "=" * 80)
    print("💰 ALL EXPENSES")
    print("=" * 80)
    print(f"{'#':<4} {'Amount':<12} {'Category':<15} {'Date':<20} {'Description'}")
    print("-" * 80)
    
    total = 0
    for i, exp in enumerate(expenses, 1):
        date_str = exp.get('date', 'N/A')[:16]  # Show date and time
        print(f"{i:<4} ₹{exp['amount']:<10.2f} {exp['category']:<15} {date_str:<20} {exp['description']}")
        total += exp['amount']
    
    print("=" * 80)
    print(f"Total Spent: ₹{total:.2f}")
    print("=" * 80)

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
    
    print("\n" + "=" * 70)
    print("📂 EXPENSES BY CATEGORY")
    print("=" * 70)
    
    for category, items in sorted(categories.items()):
        cat_total = sum(item['amount'] for item in items)
        print(f"\n🏷️  {category.upper()} - Total: ₹{cat_total:.2f} ({len(items)} items)")
        print("-" * 70)
        for item in items:
            date_str = item.get('date', 'N/A')[:10]
            print(f"   {date_str} | ₹{item['amount']:<10.2f} | {item['description']}")
    
    print("=" * 70)

def get_category_summary():
    """Show spending summary by category"""
    if not expenses:
        print("\n📭 No expenses to summarize!")
        return
    
    categories = {}
    for exp in expenses:
        cat = exp['category']
        categories[cat] = categories.get(cat, 0) + exp['amount']
    
    print("\n" + "=" * 60)
    print("📊 CATEGORY SPENDING SUMMARY")
    print("=" * 60)
    
    total = sum(categories.values())
    
    # Create visual bar chart
    for category, amount in sorted(categories.items(), key=lambda x: x[1], reverse=True):
        percentage = (amount / total) * 100 if total > 0 else 0
        bar_length = int(percentage / 2)  # Scale for display
        bar = "█" * bar_length
        print(f"{category:<15} | ₹{amount:<10.2f} | {percentage:>5.1f}% {bar}")
    
    print("=" * 60)
    print(f"{'TOTAL':<15} | ₹{total:<10.2f} | 100.0%")
    print("=" * 60)

def delete_expense():
    """Delete an expense by index"""
    if not expenses:
        print("\n📭 No expenses to delete!")
        return
    
    view_all_expenses()
    try:
        index = int(input("\nEnter expense number to delete (0 to cancel): "))
        if index == 0:
            print("❌ Cancelled")
            return
        
        index -= 1
        if 0 <= index < len(expenses):
            deleted = expenses.pop(index)
            save_expenses()
            print(f"✅ Deleted: ₹{deleted['amount']} - {deleted['description']}")
        else:
            print("❌ Invalid expense number!")
    except ValueError:
        print("❌ Please enter a valid number!")

def get_total():
    """Calculate total expenses"""
    total = sum(exp['amount'] for exp in expenses)
    return total

def search_expenses():
    """Search expenses by keyword"""
    if not expenses:
        print("\n📭 No expenses to search!")
        return
    
    keyword = input("Enter search keyword: ").lower()
    results = [exp for exp in expenses if keyword in exp['description'].lower() 
               or keyword in exp['category'].lower()]
    
    if not results:
        print(f"\n❌ No expenses found matching '{keyword}'")
        return
    
    print(f"\n🔍 Found {len(results)} result(s) for '{keyword}':")
    print("=" * 80)
    for i, exp in enumerate(results, 1):
        date_str = exp.get('date', 'N/A')[:16]
        print(f"{i}. ₹{exp['amount']:<10.2f} | {exp['category']:<15} | {date_str} | {exp['description']}")
    print("=" * 80)

def get_input_with_validation(prompt, input_type=str, allow_empty=False):
    """Get validated input from user"""
    while True:
        try:
            value = input(prompt)
            if not allow_empty and not value.strip():
                print("❌ Input cannot be empty!")
                continue
            if input_type == float:
                return float(value)
            return value
        except ValueError:
            print(f"❌ Invalid input! Please enter a valid {input_type.__name__}.")

def display_menu():
    """Display main menu"""
    print("\n" + "=" * 50)
    print("   💸 EXPENSE TRACKER - TEAM PROJECT")
    print("=" * 50)
    print("\n📊 Menu:")
    print("  1. ➕ Add Expense")
    print("  2. 📋 View All Expenses")
    print("  3. 📂 View by Category")
    print("  4. 📊 Category Summary")
    print("  5. 🗑️  Delete Expense")
    print("  6. 🔍 Search Expenses")
    print("  7. 💰 View Total")
    print("  8. ❌ Exit")
    print("=" * 50)

def main():
    """Main function to run expense tracker"""
    print("\n✨ Welcome to Team Expense Tracker! ✨")
    load_expenses()
    
    while True:
        display_menu()
        choice = input("\n👉 Enter your choice (1-8): ")
        
        if choice == '1':
            amount = get_input_with_validation("Enter amount (₹): ", float)
            print("\nCategories: Food, Transport, Shopping, Entertainment, Bills, Other")
            category = get_input_with_validation("Enter category: ")
            description = get_input_with_validation("Enter description: ")
            add_expense(amount, category, description)
        
        elif choice == '2':
            view_all_expenses()
        
        elif choice == '3':
            view_by_category()
        
        elif choice == '4':
            get_category_summary()
        
        elif choice == '5':
            delete_expense()
        
        elif choice == '6':
            search_expenses()
        
        elif choice == '7':
            total = get_total()
            print(f"\n💰 Total Expenses: ₹{total:.2f}")
        
        elif choice == '8':
            save_expenses()
            print("\n👋 Thank you for using Expense Tracker! Goodbye!\n")
            break
        
        else:
            print("\n❌ Invalid choice! Please select 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()