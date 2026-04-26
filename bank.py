
import mysql.connector

# ---------------- DATABASE CONNECTION ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="bank_db"
)

cursor = conn.cursor()

# ---------------- BANK CLASS ----------------
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

        # check if user exists in DB
        cursor.execute("SELECT * FROM accounts WHERE name=%s", (self.name,))
        data = cursor.fetchone()

        if data is None:
            # insert new user
            cursor.execute(
                "INSERT INTO accounts (name, balance) VALUES (%s, %s)",
                (self.name, self.__balance)
            )
            conn.commit()
        else:
            # load balance from DB
            self.__balance = data[2]

    # ---------------- SAVE TO DB ----------------
    def update_db(self):
        cursor.execute(
            "UPDATE accounts SET balance=%s WHERE name=%s",
            (self.__balance, self.name)
        )
        conn.commit()

    # ---------------- DEPOSIT ----------------
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.update_db()
            print(f"✅ ₹{amount} deposited successfully")
        else:
            print("❌ Invalid deposit amount")

    # ---------------- WITHDRAW ----------------
    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Invalid withdraw amount")
        elif amount > self.__balance:
            print("❌ Insufficient balance")
        else:
            self.__balance -= amount
            self.update_db()
            print(f"✅ ₹{amount} withdrawn successfully")

    # ---------------- BALANCE ----------------
    def get_balance(self):
        cursor.execute("SELECT balance FROM accounts WHERE name=%s", (self.name,))
        return cursor.fetchone()[0]

    # ---------------- SHOW ----------------
    def show(self):
        print("\n========================")
        print("🏦 ACCOUNT DETAILS")
        print("========================")
        print("👤 Name   :", self.name)
        print("💰 Balance:", self.get_balance())
        print("========================")


# ---------------- MAIN PROGRAM ----------------

name = input("Enter your name: ")

while True:
    try:
        balance = int(input("Enter initial deposit: "))
        if balance < 0:
            print("❌ Balance cannot be negative")
        else:
            break
    except:
        print("❌ Enter valid number")

account = BankAccount(name, balance)

while True:
    print("\n===== BANK MENU =====")
    print("1. Show Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")

    try:
        choice = int(input("Enter choice: "))
    except:
        print("❌ Enter valid number")
        continue

    if choice == 1:
        account.show()

    elif choice == 2:
        amt = int(input("Enter deposit amount: "))
        account.deposit(amt)

    elif choice == 3:
        amt = int(input("Enter withdraw amount: "))
        account.withdraw(amt)

    elif choice == 4:
        print("💰 Current Balance:", account.get_balance())

    elif choice == 5:
        print("👋 Thank you for using Banking System")
        break

    else:
        print("❌ Invalid choice")