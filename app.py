from flask import Flask, render_template, request
import sqlite3
import math
import re
import random
import string

app = Flask(__name__)

# ----------------------------
# DATABASE
# ----------------------------

def init_db():
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS analysis(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        password_length INTEGER,
        strength TEXT,
        entropy REAL
    )
    """)

    conn.commit()
    conn.close()

init_db()

# ----------------------------
# PASSWORD GENERATOR
# ----------------------------

def generate_password(length=14):

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ''.join(
        random.choice(characters)
        for _ in range(length)
    )

    return password

# ----------------------------
# ENTROPY CALCULATION
# ----------------------------

def calculate_entropy(password):

    charset = 0

    if re.search(r'[a-z]', password):
        charset += 26

    if re.search(r'[A-Z]', password):
        charset += 26

    if re.search(r'[0-9]', password):
        charset += 10

    if re.search(r'[^A-Za-z0-9]', password):
        charset += 32

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)

    return round(entropy, 2)

# ----------------------------
# PASSWORD ANALYSIS
# ----------------------------

def analyze_password(password):

    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 25
    else:
        suggestions.append(
            "Increase password length to 12+ characters"
        )

    if re.search(r'[a-z]', password):
        score += 15
    else:
        suggestions.append(
            "Add lowercase letters"
        )

    if re.search(r'[A-Z]', password):
        score += 15
    else:
        suggestions.append(
            "Add uppercase letters"
        )

    if re.search(r'[0-9]', password):
        score += 15
    else:
        suggestions.append(
            "Add numbers"
        )

    if re.search(r'[^A-Za-z0-9]', password):
        score += 20
    else:
        suggestions.append(
            "Add special characters"
        )

    weak_patterns = [
        "password",
        "123456",
        "admin",
        "qwerty",
        "abcdef"
    ]

    for pattern in weak_patterns:
        if pattern in password.lower():
            score -= 20
            suggestions.append(
                "Common password pattern detected"
            )
            break

    score = max(0, min(score, 100))

    if score >= 80:
        strength = "Strong"
        color = "#00ff99"

    elif score >= 50:
        strength = "Medium"
        color = "#ffc107"

    else:
        strength = "Weak"
        color = "#ff4d6d"

    return strength, score, suggestions, color

# ----------------------------
# ROUTE
# ----------------------------

@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    generated_password = generate_password()

    if request.method == "POST":

        password = request.form["password"]

        strength, score, suggestions, color = analyze_password(password)

        entropy = calculate_entropy(password)

        conn = sqlite3.connect("passwords.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO analysis(
            password_length,
            strength,
            entropy
        )
        VALUES (?, ?, ?)
        """,
        (
            len(password),
            strength,
            entropy
        ))

        conn.commit()
        conn.close()

        result = {
            "strength": strength,
            "score": score,
            "entropy": entropy,
            "length": len(password),
            "suggestions": suggestions,
            "color": color
        }

    return render_template(
        "index.html",
        result=result,
        generated_password=generated_password
    )

# ----------------------------
# MAIN
# ----------------------------

if __name__ == "__main__":
    app.run(debug=True)