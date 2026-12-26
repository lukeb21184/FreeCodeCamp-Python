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
