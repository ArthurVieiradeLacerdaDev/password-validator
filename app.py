from flask import Flask, request, jsonify
import string
import secrets
import re

app = Flask(__name__)

def check_password_strength(password):
    # Regras: mín 8 chars, 1 maiúscula, 1 minúscula, 1 número, 1 caractere especial
    if len(password) < 8: return False
    if not re.search(r"[a-z]", password): return False
    if not re.search(r"[A-Z]", password): return False
    if not re.search(r"[0-9]", password): return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password): return False
    return True

@app.route('/validate', methods=['POST'])
def validate():
    data = request.get_json()
    password = data.get('password', '')
    is_secure = check_password_strength(password)
    return jsonify({'secure': is_secure})

@app.route('/generate', methods=['GET'])
def generate():
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    while True:
        # Gera senhas de 12 caracteres até que uma atenda a todos os critérios de segurança
        pwd = ''.join(secrets.choice(alphabet) for _ in range(12))
        if check_password_strength(pwd):
            return jsonify({'password': pwd})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)