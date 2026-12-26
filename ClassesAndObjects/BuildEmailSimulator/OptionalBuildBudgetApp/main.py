class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False
        self.ledger.append({"amount": -amount, "description": description})
        return True
        
    def get_balance(self):
        return sum(entry["amount"] for entry in self.ledger)

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False
        self.withdraw(amount, f"Transfer to {category.name}")
        category.deposit(amount, f"Transfer from {self.name}")
        return True

    def __len__(self):
        return len(self.ledger)

    def __getitem__(self, index):
        return self.ledger[index]

    def __iter__(self):
        return iter(self.ledger)

    def __str__(self):
        title = self.name[:30].center(30, "*")
        lines = [title]

    for entry in self.ledger:
            desc = entry["description"][:23].ljust(23)
            amount_str = f"{entry['amount']:.2f}"
            if len(amount_str) > 7:
                amount_str = amount_str[:7]
            lines.append(f"{desc}{amount_str.rjust(7)}")

        total = f"Total: {self.get_balance():.2f}".ljust(30)
        lines.append(total)
        return "\n".join(lines)

    def create_spend_summary(categories):
    if not categories:
        return {}

    spending = {}
    total_spent = 0.0

    for category in categories:
        cat_spent = sum(
            -entry["amount"] for entry in category.ledger if entry["amount"] < 0
        )
        spending[category.name] = cat_spent
        total_spent += cat_spent

    if total_spent == 0:
        return {category.name: 0.0 for category in categories}

    return {
        category.name: round((spending[category.name] / total_spent) * 100, 2)
        for category in categories
    }
