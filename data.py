import random
import string
from uuid import uuid4


def generate_email():
    unique_part = uuid4().hex[:8]
    number = random.randint(100, 999)
    return f"marina_glinskaya_50_{unique_part}_{number}@ya.ru"


def generate_password():
    symbols = string.ascii_letters + string.digits
    return "".join(random.choices(symbols, k=8))