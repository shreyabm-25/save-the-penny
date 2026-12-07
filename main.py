from tracker import ExpenseTracker, CATEGORIES


def get_budget() -> float:
    """Prompt until a valid budget greater than zero is entered."""
    while True:
        try:
            budget = float(input("Enter monthly budget: ").strip())
            if budget <= 0:
                print("Budget must be more than zero.")
                continue
            return budget
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")


def main():
    budget = get_budget()
    tracker = ExpenseTracker(budget, "expenses.csv")

    while True:
        print("\n===== SAVE THE PIGGY =====")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Summary")
        print("4. Piggy's mood")
        print("5. My badges")
        print("6. Pie chart")
        print("0. Save and exit")

        try:
            choice = int(input("Enter your choice: ").strip())
        except ValueError:
            print("Invalid choice. Please enter a number from 0 to 6.")
            continue

        if choice == 0:
            tracker.save_expenses()
            print("Expenses saved to expenses.csv. Goodbye!")
            break

        elif choice == 1:
            try:
                amount = float(input("Enter amount: ").strip())
                print(f"Categories: {', '.join(CATEGORIES)}")
                category = input("Enter category: ").strip()
                note = input("Enter note: ").strip()
                tracker.add_expense(amount, category, note)
                print("Expense added.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == 2:
            if not tracker.expenses:
                print("\nNo expenses recorded yet.")
            else:
                print(f"\n{'Date':<12} {'Category':<10} {'Amount':>8}  {'Note'}")
                print("-" * 46)
                for exp in tracker.expenses:
                    print(
                        f"{exp['date']:<12} {exp['category']:<10} "
                        f"{exp['amount']:>8.2f}  {exp['note']}"
                    )

        elif choice == 3:
            s = tracker.get_summary()
            print(f"\nTotal spent : {s['total_spent']:.0f}")
            print(f"Money left  : {s['money_left']:.0f}")
            print(f"Budget used : {s['budget_used']:.0f}%")

        elif choice == 4:
            mood, msg = tracker.get_mood()
            print(f"\nPiggy is {mood}: {msg}")

        elif choice == 5:
            badges = tracker.get_badges()
            if badges:
                print("\nBadges: " + ", ".join(badges))
            else:
                print("\nBadges: None yet. Add an expense to earn First Step!")

        elif choice == 6:
            tracker.show_pie_chart()

        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()
