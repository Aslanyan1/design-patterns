class Notifier:
    def send(self, message):
        print("Sending an email", message)


class SMSDecorator(Notifier):
    def __init__(self, base):
        self.base = base

    def send(self, message):
        self.base.send(message)
        print("Sending an SMS   ", message)


notifier = SMSDecorator(Notifier())
notifier.send("Hello")
