# 14. Abstract Base Class
# Create an abstract Notification class with send(). Implement EmailNotification, SMSNotification, and
# PushNotification.
from abc import ABC,abstractmethod

class Notification:
    def __init__(self, msg):
        self.msg = msg

    @abstractmethod
    def send(self):
        pass

class EmailNotification(Notification):

    def __init__(self, msg, subject):
        super().__init__(msg)
        self.subject = subject

    def send(self):
        print(f"Email: {self.msg}")

class SMSNotification(Notification):

    def __init__(self, msg):
        super().__init__(msg)

    def send(self,):
        print(f"SMS: {self.msg}")

class PushNotification(Notification):

    def __init__(self, msg):
        super().__init__(msg)

    def send(self):
        print(f"Push Notification: {self.msg}")

n1 = EmailNotification("OTP is 4567","OTP")
n2 = SMSNotification("OTP is 4567")
n3 = PushNotification("Sent a msg")

n1.send()
n2.send()
n3.send()
