class EmailService:
    def send(self, to, message):
        print(f"Sending {to} {message}")


class UserRegistration:
    def __init__(self, email_service):
        self.email_service = email_service

    def register(self, email):
        self.email_service.send(email, 'welcome')


registration = UserRegistration(EmailService())

registration.register('test')


class FakeEmailService:
    def __init__(self):
        self.sent = []

    def send(self, to, message):
        self.sent.append((to, message))

registration = UserRegistration(FakeEmailService())

registration.register("test")

