import random
import string


def generate_email():
    number = random.randint(100, 999)
    return f"marina_glinskaya_50_{number}@ya.ru"


def generate_password():
    symbols = string.ascii_letters + string.digits
    return "".join(random.choices(symbols, k=8))