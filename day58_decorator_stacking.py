# ==========================================
# Day 58 — Lambda, Closures & Decorators
# ==========================================


# ------------------------------------------
#  DECORATOR STACKING
# ------------------------------------------
# Multiple decorators add different behaviours
# around the same original function.

def notification_system(func):

    def wrapper(*args, **kwargs):

        print("Notification system started")

        result = func(*args, **kwargs)

        print("Notification system completed")

        return result

    return wrapper

def notification_result(func):

    def wrapper(*args, **kwargs):

        result = func(*args, **kwargs)

        print("Notification result:", result)

        return result

    return wrapper

@notification_system
@notification_result
def send_email(message):

    print("Email sent:", message)

    return "Email successful"

print("\nDecorator Stacking:")

email_result = send_email("Welcome!")