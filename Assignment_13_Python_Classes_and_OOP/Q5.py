"""Q5. Notification Dispatcher - Polymorphism (Beginner)"""


class EmailNotification:
    def send(self, message):
        print(f"  [EMAIL] To inbox: {message}")


class SMSNotification:
    def send(self, message):
        print(f"  [SMS] To phone: {message[:160]}")


class PushNotification:
    def send(self, message):
        print(f"  [PUSH] To app: {message}")


def notify_all(notifications, message):
    for notification in notifications:
        notification.send(message)


# Added later WITHOUT changing notify_all()
class WhatsAppNotification:
    def send(self, message):
        print(f"  [WHATSAPP] To chat: {message}")


if __name__ == "__main__":
    channels = [EmailNotification(), SMSNotification(), PushNotification()]
    print("Dispatch #1:")
    notify_all(channels, "Your order has been shipped.")

    channels.append(WhatsAppNotification())
    print("\nDispatch #2 (WhatsApp added, dispatcher unchanged):")
    notify_all(channels, "Your order is out for delivery.")

    print("\nWhere polymorphism occurs:")
    print("  Inside notify_all(), the same call 'notification.send(message)' runs a")
    print("  different send() depending on each object's class (duck typing). The")
    print("  dispatcher never checks the type, so new channels plug in without changes.")
