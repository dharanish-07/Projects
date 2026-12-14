class Category:
    def __init__(self,name):
        self.name=name
        self.ledger=[]
    def deposit(self,amount,description=""):
        self.ledger.append({'amount': amount, 'description': description})  
    def withdraw(self,amount,description=""):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False
    def get_balance(self):
        total=0
        for item in self.ledger:
            total+= item['amount']

        return total
    
    def check_funds(self,amount):
        if amount>self.get_balance():
            return False
        return True
    def transfer(self,amount,category):
        if self.check_funds(amount):
            self.withdraw(amount,"Transfer to "+category.name)
            category.deposit(amount,"Transfer from "+self.name)
            return True
        return False
    def __str__(self):
        output= f"{self.name:*^30}"+"\n"
        for item in self.ledger:
            amount=f"{item['amount']:.2f}"
            description=item['description'][:23]
            output+=f"{description:<23}{amount:>7}\n"
        output += "Total: " + f"{self.get_balance():.2f}"
        return output
    
def create_spend_chart(categories):
    spent = []

    for category in categories:
        total = 0

        for item in category.ledger:
            if item['amount'] < 0:
                total += abs(item['amount'])

        spent.append(total)

    total_spend = sum(spent)

    percentage = []

    for amount in spent:
        if total_spend == 0:
            percentage.append(0)
        else:
            percent = int(amount / total_spend * 100 // 10 * 10)
            percentage.append(percent)

    output = "Percentage spent by category\n"

    for i in range(100, -1, -10):
        output += f"{i:>3}| "

        for percent in percentage:
            if percent >= i:
                output += "o  "
            else:
                output += "   "

        output += "\n"

    output += "    " + "-" * (len(categories) * 3 + 1)

    max_length = max(len(category.name) for category in categories)

    for i in range(max_length):
        output += "\n     "

        for category in categories:
            if i < len(category.name):
                output += category.name[i] + "  "
            else:
                output += "   "

    return output
