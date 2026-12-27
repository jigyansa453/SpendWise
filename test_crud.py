
from database.db import (
    init_db,
    add_user,
    get_user,
    update_income,
    add_recurring_expense,
    get_recurring_expenses,
    add_transaction,
    get_transactions,
    update_transaction,
    delete_transaction
)

# Make sure database exists
init_db()

print("\n--- USER REGISTRATION ---")

# 1. CREATE USER
user_id = add_user(
    "Rahul",
    "18-24",
    "Student",
    8000
)

print("User created. ID:", user_id)


# 2. READ USER
user = get_user(user_id)

print("\nUser Information:")
print("Name:", user["name"])
print("Occupation:", user["occupation"])
print("Monthly Income:", user["monthly_income"])


# 3. UPDATE INCOME
update_income(user_id, 10000)

print("\nUpdated Income:", get_user(user_id)["monthly_income"])


# 4. ADD RECURRING EXPENSE
add_recurring_expense(
    user_id,
    "Internet Bill",
    500,
    "Bills",
    10
)

print("\nRecurring Expenses:")

for expense in get_recurring_expenses(user_id):
    print(expense["expense_name"], expense["amount"])


# 5. ADD TRANSACTION
transaction_id = add_transaction(
    user_id,
    "Lunch",
    200,
    "Food",
    "2026-12-25",
    "UPI",
    "College lunch"
)

print("\nTransaction Added. ID:", transaction_id)


# 6. READ TRANSACTIONS
print("\nTransaction History:")

for transaction in get_transactions(user_id):
    print(
        transaction["title"],
        transaction["amount"],
        transaction["date"]
    )


# 7. UPDATE TRANSACTION
update_transaction(
    transaction_id,
    user_id,
    "College Lunch",
    250,
    "Food",
    "2026-12-25",
    "UPI",
    "Updated lunch amount"
)

print("\nAfter Updating:")

for transaction in get_transactions(user_id):
    print(transaction["title"], transaction["amount"])


# 8. DELETE TRANSACTION
delete_transaction(transaction_id, user_id)

print("\nAfter Deleting:")
print("Remaining transactions:", len(get_transactions(user_id)))

print("\nCRUD TEST COMPLETED!")
