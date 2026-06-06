import string
import random

COMMON_PASSWORDS = [
    "password",
    "123456",
    "qwerty",
    "admin",
    "welcome",
    "password123"
]

PASSWORD_FILE = "old_passwords.txt"

def is_reused(password):
    try:
        with open(PASSWORD_FILE, "r") as file:
            old_passwords = file.read().splitlines()
        return password in old_passwords
    except FileNotFoundError:
        return False

def save_password(password):
    with open(PASSWORD_FILE, "a") as file:
        file.write(password + "\n")

def generate_password(length=12):
    uppercase = random.choice(string.ascii_uppercase)
    lowercase = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice(string.punctuation)

    remaining = ''.join(
        random.choice(
            string.ascii_letters +
            string.digits +
            string.punctuation
        )
        for _ in range(length - 4)
    )

    password = list(
        uppercase +
        lowercase +
        digit +
        special +
        remaining
    )

    random.shuffle(password)

    return ''.join(password)

def analyze_password(password):
    score = 0
    feedback = []
    passed_checks = []

    if len(password) >= 8:
        score += 1
        passed_checks.append("Length >= 8")
    else:
        feedback.append("Password should be at least 8 characters long.")

    if len(password) >= 12:
        score += 1
        passed_checks.append("Length >= 12")

    if any(ch.isupper() for ch in password):
        score += 1
        passed_checks.append("Uppercase Letter")
    else:
        feedback.append("Add uppercase letters.")

    if any(ch.islower() for ch in password):
        score += 1
        passed_checks.append("Lowercase Letter")
    else:
        feedback.append("Add lowercase letters.")

    if any(ch.isdigit() for ch in password):
        score += 1
        passed_checks.append("Number")
    else:
        feedback.append("Add numbers.")

    if any(ch in string.punctuation for ch in password):
        score += 1
        passed_checks.append("Special Character")
    else:
        feedback.append("Add special characters.")

    if password.lower() in COMMON_PASSWORDS:
        feedback.append("Password is too common.")
        score -= 2

    if is_reused(password):
        feedback.append("Password has been used before.")
        score -= 2

    score = max(score, 0)

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    return strength, score, feedback, passed_checks

print("====================================")
print("      PASSWORD STRENGTH ANALYZER")
print("====================================")

password = input("\nEnter Password: ")

strength, score, feedback, checks = analyze_password(password)

print("\n========== PASSWORD REPORT ==========")
print(f"Score      : {score}/6")
print(f"Strength   : {strength}")

print("\nChecks Passed:")
for item in checks:
    print("O", item)

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("X", item)

if strength != "Strong":
    print("\nSuggested Strong Password:")
    print(generate_password())

print("====================================")

if not is_reused(password):
    save_password(password)