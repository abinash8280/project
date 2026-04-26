
import PySimpleGUI as sg

# ===================== OOP ACCOUNT CLASS =====================
class Account:
    def __init__(self, acc_no, name):
        self.acc_no = acc_no
        self.name = name
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited: {amount}")
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: {amount}")
            return True
        return False

    def transfer(self, target, amount):
        if self.withdraw(amount):
            target.deposit(amount)
            self.transactions.append(f"Transferred {amount} to {target.acc_no}")
            return True
        return False


# ===================== BANK SYSTEM =====================
class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, acc_no, name):
        if acc_no in self.accounts:
            return False
        self.accounts[acc_no] = Account(acc_no, name)
        return True

    def get_account(self, acc_no):
        return self.accounts.get(acc_no)


bank = Bank()


# ===================== GUI FUNCTIONS =====================

def login_window():
    layout = [
        [sg.Text("🏦 BANK LOGIN", font=("Arial", 18))],
        [sg.Text("Account No"), sg.Input(key="acc")],
        [sg.Text("Name"), sg.Input(key="name")],
        [sg.Button("Login / Create"), sg.Button("Exit")]
    ]

    return sg.Window("Bank System", layout)


def dashboard_window(account):
    layout = [
        [sg.Text(f"Welcome {account.name}", font=("Arial", 16))],
        [sg.Text(f"Account No: {account.acc_no}")],
        [sg.Text(f"Balance: {account.balance}", key="balance")],

        [sg.Button("Deposit"), sg.Button("Withdraw")],
        [sg.Button("Transfer"), sg.Button("Transactions")],
        [sg.Button("Refresh"), sg.Button("Logout")]
    ]

    return sg.Window("Dashboard", layout)


def input_popup(title):
    layout = [
        [sg.Text(title)],
        [sg.Input(key="val")],
        [sg.Button("OK"), sg.Button("Cancel")]
    ]
    win = sg.Window(title, layout)

    event, values = win.read()
    win.close()

    if event == "OK":
        return values["val"]
    return None


def transfer_popup():
    layout = [
        [sg.Text("To Account"), sg.Input(key="to")],
        [sg.Text("Amount"), sg.Input(key="amt")],
        [sg.Button("Send"), sg.Button("Cancel")]
    ]

    win = sg.Window("Transfer Money", layout)
    event, values = win.read()
    win.close()

    if event == "Send":
        return values["to"], values["amt"]
    return None, None


def transactions_popup(account):
    text = "\n".join(account.transactions) if account.transactions else "No transactions yet"

    layout = [
        [sg.Text("Transaction History")],
        [sg.Multiline(text, size=(40, 10))],
        [sg.Button("Close")]
    ]

    win = sg.Window("Transactions", layout)
    win.read()
    win.close()


# ===================== MAIN APP =====================
def main():
    window = login_window()
    current_account = None

    while True:
        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Exit":
            break

        # LOGIN
        if event == "Login / Create":
            acc_no = values["acc"]
            name = values["name"]

            if acc_no == "" or name == "":
                sg.popup("Please fill all fields")
                continue

            if acc_no not in bank.accounts:
                bank.create_account(acc_no, name)

            current_account = bank.get_account(acc_no)
            window.close()
            window = dashboard_window(current_account)

        # DASHBOARD ACTIONS
        if current_account:

            if event == "Deposit":
                amt = input_popup("Enter Deposit Amount")
                if amt:
                    current_account.deposit(float(amt))

            if event == "Withdraw":
                amt = input_popup("Enter Withdraw Amount")
                if amt:
                    if not current_account.withdraw(float(amt)):
                        sg.popup("Insufficient Balance")

            if event == "Transfer":
                to_acc, amt = transfer_popup()
                if to_acc and amt:
                    target = bank.get_account(to_acc)
                    if target:
                        current_account.transfer(target, float(amt))
                    else:
                        sg.popup("Target account not found")

            if event == "Transactions":
                transactions_popup(current_account)

            if event == "Refresh":
                window["balance"].update(f"Balance: {current_account.balance}")

            if event == "Logout":
                window.close()
                window = login_window()
                current_account = None


    window.close()


# ===================== RUN =====================
main()