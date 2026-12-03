import base64
import os
from flask import Flask, render_template, request
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.fernet import Fernet, InvalidToken

app = Flask(__name__)

# Zero-width characters for hiding encrypted text inside normal WhatsApp text
ZERO_WIDTH_MAP = {'0': '\u200b', '1': '\u200c'}
REVERSE_MAP = {'\u200b': '0', '\u200c': '1'}

def derive_key(password: str, salt: bytes) -> bytes:
    """Password aur salt se 32-byte encryption key generate karta hai."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def hide_in_cover_text(cover_text: str, secret_payload: str) -> str:
    """Encrypted payload ko binary mein badal kar invisible characters mein chhupata hai."""
    binary = ''.join(format(ord(char), '08b') for char in secret_payload)
    invisible_str = ''.join(ZERO_WIDTH_MAP[bit] for bit in binary)
    if len(cover_text) > 1:
        return cover_text[0] + invisible_str + cover_text[1:]
    return cover_text + invisible_str

def extract_from_cover_text(stego_text: str) -> str:
    """WhatsApp message se invisible characters nikal kar wapas payload banata hai."""
    bits = ''.join(REVERSE_MAP[ch] for ch in stego_text if ch in REVERSE_MAP)
    if not bits:
        return ""
    # Ensure complete 8-bit bytes only
    valid_len = len(bits) - (len(bits) % 8)
    chars = [chr(int(bits[i:i+8], 2)) for i in range(0, valid_len, 8)]
    return ''.join(chars)

def scan_message(text: str) -> dict:
    """Message ko scan karke check karta hai ki usme hidden characters hain ya nahi."""
    zero_width_chars = {'\u200b', '\u200c', '\u200d', '\ufeff'}
    hidden_count = sum(1 for ch in text if ch in zero_width_chars)
    total_length = len(text)
    visible_length = total_length - hidden_count
    
    return {
        'is_suspicious': hidden_count > 0,
        'hidden_count': hidden_count,
        'visible_length': visible_length,
        'total_length': total_length,
        'estimated_payload_bytes': hidden_count // 8
    }

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    scan_report = None
    error = None
    mode = 'encrypt'

    if request.method == 'POST':
        mode = request.form.get('mode')
        password = request.form.get('password', '').strip()

        if mode == 'encrypt':
            secret_msg = request.form.get('secret_msg', '').strip()
            cover_msg = request.form.get('cover_msg', 'Hey, kaise ho?').strip()

            if not secret_msg or not password:
                error = "Secret message aur password dono zaroori hain."
            else:
                salt = os.urandom(16)
                key = derive_key(password, salt)
                f = Fernet(key)
                encrypted_bytes = f.encrypt(secret_msg.encode())
                
                combined = base64.urlsafe_b64encode(salt + encrypted_bytes).decode()
                result = hide_in_cover_text(cover_msg, combined)

        elif mode == 'decrypt':
            whatsapp_msg = request.form.get('whatsapp_msg', '')
            if not whatsapp_msg or not password:
                error = "WhatsApp message paste karein aur password dalein."
            else:
                try:
                    extracted_b64 = extract_from_cover_text(whatsapp_msg)
                    if not extracted_b64:
                        raise ValueError("Is text mein koi hidden message nahi mila.")
                    
                    raw_data = base64.urlsafe_b64decode(extracted_b64.encode())
                    salt, encrypted_bytes = raw_data[:16], raw_data[16:]
                    
                    key = derive_key(password, salt)
                    f = Fernet(key)
                    result = f.decrypt(encrypted_bytes).decode()
                except InvalidToken:
                    error = "Galat password! Message decrypt nahi ho saka."
                except Exception as e:
                    error = f"Decryption fail: {str(e)}"

        elif mode == 'scan':
            suspect_msg = request.form.get('suspect_msg', '')
            if not suspect_msg:
                error = "Scan karne ke liye koi message paste karein."
            else:
                scan_report = scan_message(suspect_msg)

    return render_template('index.html', result=result, scan_report=scan_report, error=error, mode=mode)

if __name__ == '__main__':
    app.run(debug=True)
