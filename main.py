# 6-masala
from abc import ABC, abstractmethod

class Media(ABC):
    @abstractmethod
    def play(self):
        pass

class Audio(Media):
    def play(self):
        print("Audio fayl ijro etmoqda")

class Video(Media):
    def play(self):
        print("Video fayl ijro etmoqda")

audio = Audio()
video = Video()
video.play()
video.play()
# 7-masala
from abc import ABC, abstractmethod

class Device(ABC):
    @abstractmethod
    def turn_on(self):
        pass

    @abstractmethod
    def turn_off(self):
        pass

class Laptop(Device):
    def turn_on(self):
        print("Laptop ishga tushdi")

    def turn_off(self):
        print("Laptop o'chirildi")

class Phone(Device):
    def turn_off(self):
        print("Telefon o'chirildi")

    def turn_on(self):
        print("Telefon ishga tushdi")

laptop = Laptop()
phone = Phone()

laptop.turn_off()
laptop.turn_on()
phone.turn_off()
phone.turn_on()
# 8-masala
from abc import ABC, abstractmethod

class AuthSystem(ABC):
    @abstractmethod
    def login(self, username):
        pass

    @abstractmethod
    def logout(self):
        pass

class EmailAuth(AuthSystem):
    def login(self, username):
        return f"Email orqali {username} tizimiga kirdi"

    def logout(self):
        return "Email tizimidan chiqildi"

class GoogleAuth(AuthSystem):
    def login(self, username):
        return f"Google orqali {username} tizimiga kirdi"

    def logout(self):
        return "Google tizimidan chiqildi"

email = EmailAuth()
google = GoogleAuth()

print(email.login("Ali"))
print(email.logout())
print(google.login("Ali"))
print(google.logout())
# 9-masala
from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, data):
        pass

class FileStorage(Storage):
    def save(self, data):
        return f"Faylga saqlandi: {data}"

class DatabaseStorage(Storage):
    def save(self, data):
        return f"Bazaga saqlandi: {data}"

file = FileStorage()
database = DatabaseStorage()
print(file.save("Python"))
print(database.save("Python"))
# 10-masala
from abc import ABC, abstractmethod

class MessageService(ABC):
    @abstractmethod
    def send_message(self, text):
        pass

class SMSService(MessageService):
    def send_message(self, text):
        return f"SMS yuborildi: {text}"

class EmailService(MessageService):
    def send_message(self, text):
        return f"Email yuborildi: {text}"

sms = SMSService()
email = EmailService()
print(sms.send_message("Salom!"))
print(email.send_message("Salom!"))


