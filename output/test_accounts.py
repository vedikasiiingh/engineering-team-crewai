import unittest
from unittest.mock import patch
from accounts import Account, Transaction, get_share_price

class TestAccount(unittest.TestCase):

    def test_init(self):
        account = Account(1000)
        self.assertEqual(account.initial_deposit, 1000)
        self.assertEqual(account.balance, 1000)
        self.assertEqual(account.holdings, {})
        self.assertEqual(account.transactions, [])

    def test_deposit(self):
        account = Account(1000)
        account.deposit(500)
        self.assertEqual(account.balance, 1500)
        self.assertEqual(len(account.transactions), 1)
        self.assertEqual(account.transactions[0].type, 'deposit')
        self.assertEqual(account.transactions[0].amount, 500)

    def test_withdraw(self):
        account = Account(1000)
        account.withdraw(500)
        self.assertEqual(account.balance, 500)
        self.assertEqual(len(account.transactions), 1)
        self.assertEqual(account.transactions[0].type, 'withdrawal')
        self.assertEqual(account.transactions[0].amount, 500)

    def test_withdraw_insufficient_funds(self):
        account = Account(1000)
        with self.assertRaises(ValueError):
            account.withdraw(1500)

    def test_buy(self):
        account = Account(1000)
        account.buy('AAPL', 10)
        self.assertEqual(account.balance, 900)
        self.assertEqual(account.holdings, {'AAPL': 10})
        self.assertEqual(len(account.transactions), 1)
        self.assertEqual(account.transactions[0].type, 'buy')
        self.assertEqual(account.transactions[0].symbol, 'AAPL')
        self.assertEqual(account.transactions[0].quantity, 10)

    def test_buy_insufficient_funds(self):
        account = Account(1000)
        with self.assertRaises(ValueError):
            account.buy('TSLA', 3)

    def test_sell(self):
        account = Account(1000)
        account.buy('AAPL', 10)
        account.sell('AAPL', 5)
        self.assertEqual(account.balance, 950)
        self.assertEqual(account.holdings, {'AAPL': 5})
        self.assertEqual(len(account.transactions), 2)
        self.assertEqual(account.transactions[1].type, 'sell')
        self.assertEqual(account.transactions[1].symbol, 'AAPL')
        self.assertEqual(account.transactions[1].quantity, 5)

    def test_sell_insufficient_shares(self):
        account = Account(1000)
        account.buy('AAPL', 10)
        with self.assertRaises(ValueError):
            account.sell('AAPL', 15)

    def test_get_holdings(self):
        account = Account(1000)
        account.buy('AAPL', 10)
        account.buy('TSLA', 5)
        self.assertEqual(account.get_holdings(), {'AAPL': 10, 'TSLA': 5})

    def test_get_balance(self):
        account = Account(1000)
        account.deposit(500)
        self.assertEqual(account.get_balance(), 1500)

    @patch('accounts.get_share_price')
    def test_get_profit_loss(self, mock_get_share_price):
        mock_get_share_price.return_value = 150
        account = Account(1000)
        account.buy('AAPL', 10)
        self.assertEqual(account.get_profit_loss(), 500)

    def test_get_transactions(self):
        account = Account(1000)
        account.deposit(500)
        account.buy('AAPL', 10)
        self.assertEqual(len(account.get_transactions()), 2)

if __name__ == '__main__':
    unittest.main()