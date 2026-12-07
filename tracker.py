from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt


CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")


class ExpenseTracker:
    """Manages monthly expenses, Piggy's mood, badges, CSV storage, and charts."""

    def __init__(self, budget: float, filepath: str = "expenses.csv"):
        if budget <= 0:
            raise ValueError("Budget must be greater than zero.")
        self.budget = budget
        self.filepath = filepath
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        """Load existing expenses from CSV if the file exists."""
        try:
            df = pd.read_csv(self.filepath)
            if not df.empty:
                self.expenses = df.to_dict(orient="records")
        except FileNotFoundError:
            self.expenses = []
        except pd.errors.EmptyDataError:
            self.expenses = []

    def save_expenses(self):
        """Save all expenses to the CSV file."""
        df = pd.DataFrame(self.expenses, columns=["date", "amount", "category", "note"])
        df.to_csv(self.filepath, index=False)

    def add_expense(self, amount: float, category: str, note: str):
        """Validate and add a new expense with today's date."""
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        matched_cat = None
        for cat in CATEGORIES:
            if cat.lower() == category.strip().lower():
                matched_cat = cat
                break
        if not matched_cat:
            raise ValueError(f"Invalid category. Choose from: {', '.join(CATEGORIES)}")

        self.expenses.append({
            "date": datetime.now().strftime("%Y-%m-%d"),
            "amount": float(amount),
            "category": matched_cat,
            "note": note.strip() or "-",
        })

    def get_summary(self) -> dict:
        """Calculate total spent, money left, and budget used percentage."""
        total_spent = sum(item["amount"] for item in self.expenses)
        money_left = self.budget - total_spent
        budget_used = (total_spent / self.budget) * 100
        return {
            "total_spent": total_spent,
            "money_left": money_left,
            "budget_used": budget_used,
        }

    def get_mood(self) -> tuple:
        """Return (mood, message) based on percentage of budget used."""
        used = self.get_summary()["budget_used"]
        if used < 50:
            return "Happy", "Great going!"
        elif used < 80:
            return "Okay", "Keep an eye on it."
        elif used <= 100:
            return "Worried", "Slow down!"
        else:
            return "Broke", "Piggy is empty!"

    def get_badges(self) -> list:
        """Return a list of earned badges."""
        badges = []
        count = len(self.expenses)
        used = self.get_summary()["budget_used"]

        if count >= 1:
            badges.append("First Step")
        if count >= 10:
            badges.append("Record Keeper")
        if count >= 10 and used < 80:
            badges.append("Smart Saver")
        return badges

    def show_pie_chart(self):
        """Plot a Matplotlib pie chart of spending by category."""
        if not self.expenses:
            print("No expenses to plot yet.")
            return

        df = pd.DataFrame(self.expenses)
        category_totals = df.groupby("category")["amount"].sum()

        plt.figure(figsize=(6, 6))
        plt.pie(
            category_totals.values,
            labels=category_totals.index,
            autopct="%1.1f%%",
            startangle=90,
        )
        plt.title("Monthly Spending by Category")
        plt.tight_layout()
        plt.show()
