class Notification:
    def send(self, message):
        print("Sending:", message)


class SMSNotification(Notification):
    def send(self, message):
        super().send(message)
        print("Sent via Carrier")


# Example Input
sms = SMSNotification()
sms.send("OTP: 4532")