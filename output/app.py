import gradio as gr
from accounts import Account, get_share_price

demo = Account(1000)

def create_account(initial_deposit):
    global demo
    demo = Account(initial_deposit)
    return f"Account created with initial deposit of {initial_deposit}"

def deposit(amount):
    global demo
    demo.deposit(amount)
    return f"Deposited {amount}, new balance is {demo.get_balance()}"

def withdraw(amount):
    global demo
    try:
        demo.withdraw(amount)
        return f"Withdrew {amount}, new balance is {demo.get_balance()}"
    except ValueError as e:
        return str(e)

def buy(symbol, quantity):
    global demo
    try:
        demo.buy(symbol, quantity)
        return f"Bought {quantity} {symbol}, new balance is {demo.get_balance()}"
    except ValueError as e:
        return str(e)

def sell(symbol, quantity):
    global demo
    try:
        demo.sell(symbol, quantity)
        return f"Sold {quantity} {symbol}, new balance is {demo.get_balance()}"
    except ValueError as e:
        return str(e)

def get_holdings():
    global demo
    return str(demo.get_holdings())

def get_balance():
    global demo
    return str(demo.get_balance())

def get_profit_loss():
    global demo
    return str(demo.get_profit_loss())

def get_transactions():
    global demo
    return "\n".join(str(t) for t in demo.get_transactions())

demo_interface = gr.Blocks()

with demo_interface:
    gr.Markdown("# Trading Simulation Platform")
    output_display = gr.Textbox(label="Result", lines=3)

    with gr.Row():
        gr.Markdown("## Account Creation")
        create_account_input = gr.Number(label="Initial Deposit")
        create_account_button = gr.Button("Create Account")
        create_account_button.click(create_account, inputs=create_account_input, outputs=output_display)

    with gr.Row():
        gr.Markdown("## Deposit/Withdrawal")
        deposit_input = gr.Number(label="Amount")
        deposit_button = gr.Button("Deposit")
        deposit_button.click(deposit, inputs=deposit_input, outputs=output_display)
        withdraw_button = gr.Button("Withdraw")
        withdraw_button.click(withdraw, inputs=deposit_input, outputs=output_display)

    with gr.Row():
        gr.Markdown("## Buy/Sell Shares")
        symbol_input = gr.Dropdown(label="Symbol", choices=["AAPL", "TSLA", "GOOGL"])
        quantity_input = gr.Number(label="Quantity")
        buy_button = gr.Button("Buy")
        buy_button.click(buy, inputs=[symbol_input, quantity_input], outputs=output_display)
        sell_button = gr.Button("Sell")
        sell_button.click(sell, inputs=[symbol_input, quantity_input], outputs=output_display)

    with gr.Row():
        gr.Markdown("## Account Information")
        get_holdings_button = gr.Button("Get Holdings")
        get_holdings_button.click(get_holdings, outputs=output_display)
        get_balance_button = gr.Button("Get Balance")
        get_balance_button.click(get_balance, outputs=output_display)
        get_profit_loss_button = gr.Button("Get Profit/Loss")
        get_profit_loss_button.click(get_profit_loss, outputs=output_display)
        get_transactions_button = gr.Button("Get Transactions")
        get_transactions_button.click(get_transactions, outputs=output_display)

if __name__ == "__main__":
    demo_interface.launch()