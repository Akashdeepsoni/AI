from datetime import datetime
import random
import secrets
import string

def get_current_time():
    """Returns the current date and time"""
    return datetime.now().strftime("%A, %d %B %Y, %I:%M:%S %p")

def roll_dice():
    """Returns a random number between 1 and 6, simulating a dice roll"""
    return random.randint(1, 6)

def generate_password(length=12):
    """Generates a secure random password of specified length"""
    characters = (
        string.ascii_letters+
        string.digits+
        string.punctuation
    )
    password = ""
    for _ in range(length):
        password += secrets.choice(characters)
    return password

def read_text_file(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return "Error : File not found on given path with given name"
