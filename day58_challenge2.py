# ------------------------------------------
# CHALLENGE 2: INDEPENDENT TASK MONITORING
# Concepts: Closure + nonlocal + Decorator
# ------------------------------------------

def logging(func):

    def wrapper(*args, **kwargs):

        print("Tracking started")

        result = func(*args, **kwargs)

        print("Completion stored")

        return result

    return wrapper

def create_task_application(task):

    progress = 0

    @logging
    def update_tracker():

        nonlocal progress

        result = task()

        if result:
            progress += 1

        return progress

    return update_tracker

def english_task():

    answer = input("Translate: Good morning: ")

    return answer.strip().lower() == "suprabhat"

def python_task():

    answer = input("What is 5 * 6? ")

    return answer.strip() == "30"

python_tracker = create_task_application(python_task)
english_tracker = create_task_application(english_task)

print("\nTask Monitoring:")

print("Python progress:", python_tracker())
print("English progress:", english_tracker())