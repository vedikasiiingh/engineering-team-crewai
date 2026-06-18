class Transaction:
    def __init__(self, type, amount=None, symbol=None, quantity=None):
        self.type = type
        self.amount = amount
        self.symbol = symbol
        self.quantity = quantity

    def __repr__(self):
        if self.type in ['deposit', 'withdrawal']:
            return f'{self.type}: {self.amount}'
        else:
            return f'{self.type} {self.quantity} {self.symbol}'


class Account:
    def __init__(self, initial_deposit):
        self.initial_deposit = initial_deposit
        self.balance = initial_deposit
        self.holdings = {}
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(Transaction('deposit', amount=amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError('Insufficient funds')
        self.balance -= amount
        self.transactions.append(Transaction('withdrawal', amount=amount))

    def buy(self, symbol, quantity):
        price = get_share_price(symbol)
        cost = quantity * price
        if cost > self.balance:
            raise ValueError('Insufficient funds')
        self.balance -= cost
        if symbol in self.holdings:
            self.holdings[symbol] += quantity
        else:
            self.holdings[symbol] = quantity
        self.transactions.append(Transaction('buy', symbol=symbol, quantity=quantity))

    def sell(self, symbol, quantity):
        if symbol not in self.holdings or self.holdings[symbol] < quantity:
            raise ValueError('Insufficient shares')
        price = get_share_price(symbol)
        revenue = quantity * price
        self.balance += revenue
        self.holdings[symbol] -= quantity
        if self.holdings[symbol] == 0:
            del self.holdings[symbol]
        self.transactions.append(Transaction('sell', symbol=symbol, quantity=quantity))

    def get_holdings(self):
        return self.holdings

    def get_balance(self):
        return self.balance

    def get_profit_loss(self):
        total_value = sum(get_share_price(symbol) * quantity for symbol, quantity in self.holdings.items())
        return total_value + self.balance - self.initial_deposit

    def get_transactions(self):
        return self.transactions


def get_share_price(symbol):
    prices = {
        'AAPL': 100,
        'TSLA': 500,
        'GOOGL': 2000
    }
    return prices.get(symbol, 0)


account = Account(1000)
account.deposit(500)
account.buy('AAPL', 10)
account.sell('AAPL', 5)
print(account.get_holdings())
print(account.get_balance())
print(account.get_profit_loss())
print(account.get_transactions())