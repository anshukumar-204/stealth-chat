# StealthChat — Encrypted Zero-Width Text Steganography & Forensics

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-lightgrey.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**StealthChat** is a lightweight Python Flask web application that combines **PBKDF2-HMAC-SHA256 key derivation**, **AES-based Fernet symmetric encryption**, and **Unicode Zero-Width Character Steganography** to conceal confidential messages inside ordinary text. It also includes a built-in **Forensic Scanner** to inspect incoming messages for hidden invisible characters.

---

## ⚠️ Disclaimer (Educational Purpose Only)

> **This tool is developed strictly for educational, academic, and cybersecurity research purposes.**  
> It is intended to demonstrate how cryptographic encryption and text-based steganography work together, as well as how digital forensics can detect concealed payloads in plain text. The author is not responsible for any misuse of this software. Always follow local laws and ethical guidelines.

---

## ✨ Key Features

- **Strong Password-Based Encryption:** Uses `PBKDF2HMAC` (SHA-256, 100,000 iterations, random 16-byte salt) to derive a cryptographic key from your password before encrypting with `Fernet` (AES-128-CBC + HMAC-SHA256).
- **Zero-Width Unicode Steganography:** Converts encrypted payloads into binary and maps bits to invisible Unicode characters (`\u200b` and `\u200c`), embedding them seamlessly inside normal cover text.
- **Cross-Platform Messaging Compatible:** Works across WhatsApp, Telegram, SMS, Instagram DMs, and email without altering the visible cover message.
- **Built-in Forensic Scanner:** Analyzes suspicious text to detect hidden zero-width characters (`\u200b`, `\u200c`, `\u200d`, `\ufeff`), calculating visible length, total length, invisible character count, and estimated hidden payload size in bytes.
- **Offline & Local Execution:** Runs 100% locally on PC, Kali Linux, or mobile Termux—no external servers or cloud APIs involved.

---

## 🛠️ How It Works

1. **Key Derivation & Encryption:**  
   A random 16-byte salt is generated per message. Combined with your password, `PBKDF2HMAC` derives a 32-byte key to encrypt the secret message using `Fernet`.
2. **Steganographic Encoding:**  
   The salt + ciphertext is Base64-encoded and converted into an 8-bit binary stream:
   - Binary `0` $\rightarrow$ `\u200b` (Zero-Width Space)
   - Binary `1` $\rightarrow$ `\u200c` (Zero-Width Non-Joiner)
3. **Cover Text Injection:**  
   The invisible string is injected right after the first character of the visible cover message (e.g., `"Hey, how are you doing?"`).
4. **Extraction & Forensic Analysis:**  
   - **Reveal Mode** extracts the zero-width bits, reconstructs the salt and ciphertext, and decrypts the message using the shared password.
   - **Forensic Scan Mode** audits any pasted text for Unicode anomalies without needing a password.

---
🚀 Installation & Usage
1. Kali Linux / Windows / macOS
## 📂 Project Structure
# Clone the repository
git clone [https://github.com/anshukumar-204/stealth-chat.git](https://github.com/anshukumar-204/stealth-chat.git)
cd stealth-chat

# Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate   # On Windows use: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py

2. Android (Termux)
# Update packages and install Python + pre-built cryptography
pkg update && pkg upgrade -y
pkg install git python python-cryptography -y

# Clone the repository
git clone [https://github.com/anshukumar-204/stealth-chat.git](https://github.com/anshukumar-204/stealth-chat.git)
cd stealth-chat

# Install Flask
pip install flask

# Run the application
python app.py
   

```text
stealth-chat/
├── app.py              # Flask backend, PBKDF2-Fernet crypto, stego & forensic logic
├── requirements.txt    # Python dependencies
├── LICENSE             # MIT License
├── README.md           # Project documentation
└── templates/
    └── index.html      # Responsive 3-tab web interface (Hide, Reveal, Forensic Scan)
