# ==========================================
# Day 58 — Lambda, Closures & Decorators
# ==========================================

# ------------------------------------------
#  CLOSURES
# ------------------------------------------
# Each function call creates an independent counter.
# The inner function retains access to the count variable.

def create_counter(start):

    count = start

    def update(step):
        nonlocal count

        count += step
        return count

    return update

counter_A = create_counter(5)
counter_B = create_counter(10)

print("\nClosures:")

print(counter_A(2))  # 7
print(counter_B(3))  # 13
print(counter_A(4))  # 11
print(counter_B(1))  # 14