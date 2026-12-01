# ------------------------------------------
# CHALLENGE 1: SMART PRICING SYSTEM
# Concepts: Lambda + Closure + nonlocal + Decorator
# ------------------------------------------

def log_calculation(func):

    def wrapper(*args, **kwargs):

        print("Calculation started")

        result = func(*args, **kwargs)

        print("Calculation result:", result)
        print("Calculation completed")

        return result

    return wrapper

def smart_pricing_system(price):

    def create_customer(discount):

        @log_calculation
        def calculate_price(operation):

            operated_price = operation(price)

            final_price = operated_price - (
                operated_price * discount / 100
            )

            return final_price

        def update_discount(new_discount):

            nonlocal discount
            discount = new_discount

        return calculate_price, update_discount

    return create_customer

toy_car = smart_pricing_system(2000)

customer_A, update_A = toy_car(10)
customer_B, update_B = toy_car(20)

tax = lambda price: price + (price * 5 / 100)
sale = lambda price: price - 100

print("\nSmart Pricing System:")

customer_A(tax)
customer_B(sale)

update_A(15)

customer_A(tax)
customer_B(sale)