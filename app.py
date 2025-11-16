from flask import Flask, render_template, request
import base64
from cryptography.fernet import Fernet

app = Flask(__name__)

# AES Setup
aes_key = Fernet.generate_key()
cipher_suite = Fernet(aes_key)

# Encryption/Decryption Functions
def caesar_encrypt(text, key):
    result = ''
    for char in text:
        if char.isalpha():
            shift = key % 26
            base = ord('a') if char.islower() else ord('A')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, key):
    return caesar_encrypt(text, -key)

def base64_encrypt(text):
    return base64.b64encode(text.encode()).decode()

def base64_decrypt(text):
    try:
        return base64.b64decode(text.encode()).decode()
    except:
        return "Invalid Base64"

def aes_encrypt(text):
    return cipher_suite.encrypt(text.encode()).decode()

def aes_decrypt(text):
    try:
        return cipher_suite.decrypt(text.encode()).decode()
    except:
        return "Invalid AES Input"

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ''
    if request.method == 'POST':
        text = request.form['text']
        method = request.form['method']
        action = request.form['action']
        key = request.form.get('key', '')

        try:
            if method == 'Caesar':
                key = int(key)
                result = caesar_encrypt(text, key) if action == 'Encrypt' else caesar_decrypt(text, key)
            elif method == 'Base64':
                result = base64_encrypt(text) if action == 'Encrypt' else base64_decrypt(text)
            elif method == 'AES':
                result = aes_encrypt(text) if action == 'Encrypt' else aes_decrypt(text)
        except Exception as e:
            result = f"Error: {str(e)}"

    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
