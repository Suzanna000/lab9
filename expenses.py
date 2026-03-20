from datetime import date as current_date, datetime
import csv

class ExpenseTracker:
    def __init__(self) -> None:
        self.expenses: list[dict] = []

    @staticmethod
    def _parse_date(date_str: str) -> datetime.date:
        return datetime.strptime(date_str, "%Y-%m-%d").date()

    def add_expense(
        self, amount: float, category: str, description: str = "", date: str = ""
    ) -> dict:
        if not date:
            date = current_date.today().isoformat()
        else:
            self._parse_date(date)

        expense = {
            "amount": float(amount),
            "category": category,
            "description": description,
            "date": date,
        }
        self.expenses.append(expense)
        return expense

    def get_total(self, category: str | None = None) -> float:
        if category is None:
            return sum(item["amount"] for item in self.expenses)
        return sum(item["amount"] for item in self.expenses if item["category"] == category)

    def get_by_category(self) -> dict[str, float]:
        totals: dict[str, float] = {}
        for item in self.expenses:
            item_category = item["category"]
            totals[item_category] = totals.get(item_category, 0.0) + item["amount"]
        return totals

    def get_by_date_range(self, start_date: str, end_date: str) -> list[dict]:
        start = self._parse_date(start_date)
        end = self._parse_date(end_date)
        if start > end:
            start, end = end, start

        result: list[dict] = []
        for item in self.expenses:
            item_date = self._parse_date(item["date"])
            if start <= item_date <= end:
                result.append(item)
        return result

    def get_top_categories(self, n: int = 5) -> list[tuple[str, float]]:
        totals = self.get_by_category()
        return sorted(totals.items(), key=lambda pair: pair[1], reverse=True)[:n]

    def export_csv(self, filepath: str) -> None:
        with open(filepath, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(
                csv_file, fieldnames=["amount", "category", "description", "date"]
            )
            writer.writeheader()
            writer.writerows(self.expenses)