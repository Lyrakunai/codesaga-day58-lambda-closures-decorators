# ------------------------------------------
# CHALLENGE 3: MULTIPLE NOTIFICATION SYSTEM
# Concepts: Multiple Decorators + Wrapper
# ------------------------------------------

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

@notification_system
@notification_result
def send_sms(message):

    print("SMS sent:", message)

    return "SMS successful"

@notification_system
@notification_result
def send_push_notification(message):

    print("Push notification sent:", message)

    return "Push notification successful"

print("\nMultiple Notifications:")

send_email("Welcome!")
send_sms("Your order is confirmed!")
send_push_notification("New update available!")