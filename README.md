# 🕵️ StealthChat — Encrypted Zero-Width Text Steganography & Forensics

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-lightgrey.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**StealthChat** is a lightweight Python Flask web application that combines **PBKDF2-HMAC-SHA256 key derivation**, **AES-based Fernet symmetric encryption**, and **Unicode zero-width character steganography** to conceal confidential messages inside ordinary text. It also includes a built-in **Forensic Scanner** to inspect incoming messages for hidden invisible characters.

---

## ⚠️ Disclaimer (Educational Purpose Only)

> **This tool is developed strictly for educational, academic, and cybersecurity research purposes.**
> It demonstrates how cryptographic encryption and text-based steganography work together, and how digital forensics can detect concealed payloads in plain text. The author is not responsible for any misuse of this software. Always follow local laws and ethical guidelines.

---

## 🌐 Live Demo

🚀 **Try StealthChat Online:**

🔗 **[https://stealth-chat-sy5s.onrender.com](https://stealth-chat-sy5s.onrender.com)**

Explore the application and experience encrypted zero-width text steganography with built-in forensic scanning directly in your browser.

---

## ✨ Key Features

- **Strong password-based encryption:** Uses `PBKDF2HMAC` (SHA-256, 100,000 iterations, random 16-byte salt) to derive a key from your password, then encrypts with `Fernet` (AES-128-CBC + HMAC-SHA256).
- **Zero-width Unicode steganography:** Converts the encrypted payload into binary and maps bits to invisible characters (`\u200b` and `\u200c`), embedding them inside normal cover text.
- **Messaging-app friendly:** Works across WhatsApp, Telegram, SMS, Instagram DMs and email without altering the visible cover message.
- **Built-in forensic scanner:** Detects hidden zero-width characters (`\u200b`, `\u200c`, `\u200d`, `\ufeff`) and reports visible length, total length, invisible character count and estimated hidden payload size in bytes.
- **Offline & local:** Runs 100% locally on PC, Kali Linux or Android Termux. No external servers or cloud APIs.

---

## 🛠️ How It Works

1. **Key derivation & encryption**
   A random 16-byte salt is generated per message. Together with your password, `PBKDF2HMAC` derives a 32-byte key used by `Fernet` to encrypt the secret message.

2. **Steganographic encoding**
   The salt + ciphertext is Base64-encoded and converted into an 8-bit binary stream:
   - Binary `0` → `\u200b` (Zero-Width Space)
   - Binary `1` → `\u200c` (Zero-Width Non-Joiner)

3. **Cover text injection**
   The invisible string is inserted right after the first character of the visible cover message (e.g. `"Hey, how are you doing?"`).

4. **Extraction & forensic analysis**
   - **Reveal mode** extracts the zero-width bits, rebuilds the salt and ciphertext, and decrypts using the shared password.
   - **Forensic Scan mode** audits any pasted text for Unicode anomalies, no password needed.

---

## 📂 Project Structure

```text
stealth-chat/
├── app.py              # Flask backend, PBKDF2-Fernet crypto, stego & forensic logic
├── requirements.txt    # Python dependencies
├── LICENSE             # MIT License
├── README.md           # Project documentation
└── templates/
    └── index.html      # Responsive 3-tab web UI (Hide, Reveal, Forensic Scan)
```

---

## 🚀 Installation & Usage

### 1. Kali Linux / Windows / macOS

```bash
# Clone the repository
git clone https://github.com/anshukumar-204/stealth-chat.git
cd stealth-chat

# Create a virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

Open your browser and go to: **http://127.0.0.1:5000**

### 2. Android (Termux)

```bash
# Update packages and install Python + pre-built cryptography
pkg update && pkg upgrade -y
pkg install git python python-cryptography -y

# Clone the repository
git clone https://github.com/anshukumar-204/stealth-chat.git
cd stealth-chat

# Install Flask
pip install flask

# Run the application
python app.py
```

Open Chrome/Brave on your phone and go to: **http://127.0.0.1:5000**

---

## 💡 Usage Tips

- **Use the Copy button:** Always use the in-app *Copy Text* button so the invisible zero-width characters are preserved.
- **Avoid keyboard clipboard trays:** On mobile, paste using the standard Paste popup, because some keyboards strip zero-width Unicode characters.
- **Don't edit the cover text after copying:** Adding or deleting characters in the copied message can corrupt the hidden binary stream.

---

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
