# utility .py
# utility.py

import random
import uuid

def random_number():
    print("Random Number =", random.randint(1, 100))

def otp():
    print("OTP =", random.randint(1000, 9999))

def password():
    password = ""

    for i in range(4):
        password = password + random.choice("abcdefghijklmnopqrstuvwxyz123456789")

    print("Password =", password)

def unique_id():
    print("UUID =", uuid.uuid4())


                  