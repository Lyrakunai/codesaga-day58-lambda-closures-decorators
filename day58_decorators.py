# ==========================================
# Day 58 — Lambda, Closures & Decorators
# ==========================================

# ------------------------------------------
#  DECORATORS
# ------------------------------------------
# Decorator adds monitoring behaviour
# before and after the original function.

def monitor(func):

    def wrapper(*args, **kwargs):

        print("Monitoring started")

        result = func(*args, **kwargs)

        print("Monitoring completed")

        return result

    return wrapper

@monitor
def calculate_total(price, quantity):

    return price * quantity

print("\nDecorator:")

result = calculate_total(100, 3)

print("Result:", result)