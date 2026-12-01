# ------------------------------------------
# CHALLENGE 4: DEBUGGING CLOSURE TRACKER
# Concepts: Closure + nonlocal + Decorator + Return
# ------------------------------------------

def monitor(func):

    def wrapper(*args, **kwargs):

        print("Monitoring started")

        result = func(*args, **kwargs)

        print("Monitoring completed")

        return result

    return wrapper

def create_tracker(name):

    completed_tasks = 0

    @monitor
    def complete_task():

        nonlocal completed_tasks

        completed_tasks += 1

        return completed_tasks

    @monitor
    def get_progress():

        return completed_tasks

    return complete_task, get_progress

tracker_A, progress_A = create_tracker("A")
tracker_B, progress_B = create_tracker("B")

print("\nDebugging Closure Tracker:")

print("A:", tracker_A())
print("A Progress:", progress_A())

print("B:", tracker_B())
print("B Progress:", progress_B())

# ------------------------------------------
# CHALLENGE 5: PERSONAL EXPENSE ALERT
# Concepts: Lambda + Closure + nonlocal + Decorator
# ------------------------------------------

def monitoring(func):

    def wrapper(operation, expense):

        print("Calculation started!")

        result = func(operation, expense)

        print("Calculation completed!")

        return result

    return wrapper

def personal_expense_alert(spending_limit):

    def update_limit(new_limit):

        nonlocal spending_limit
        spending_limit = new_limit

    @monitoring
    def calculation(operation, expense):

        print(f"Your current limit: {spending_limit}")
        print(f"Your expense: {expense}")

        result = operation(spending_limit, expense)

        return result

    return calculation, update_limit

# Remaining budget calculation

budget = lambda limit, expense: limit - expense

user_A, update_A = personal_expense_alert(300000)

print("\nPersonal Expense Alert:")

print("Your remaining budget:", user_A(budget, 5008))

# Update the spending limit

new_limit = int(input("Update your limit: "))

update_A(new_limit)

print("Your budget:", user_A(budget, 4000))