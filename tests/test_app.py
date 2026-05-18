import requests
import re
import time

# Aguarda 2 segundos para dar tempo de o container do Flask subir completamente
time.sleep(2)

APP_URL = "http://app:5000"

def test_validation_logic_correct():
    # Testa se a validação de segurança está correta (rejeitando fracas e aceitando fortes)
    assert requests.post(f"{APP_URL}/validate", json={"password": "weak"}).json()["secure"] == False
    assert requests.post(f"{APP_URL}/validate", json={"password": "OnlyLetters"}).json()["secure"] == False
    assert requests.post(f"{APP_URL}/validate", json={"password": "StrongPassword123!"}).json()["secure"] == True

def test_generated_password_is_truly_secure():
    # Pede para a aplicação gerar uma senha
    response = requests.get(f"{APP_URL}/generate")
    password = response.json()["password"]
    
    # Verifica manualmente no teste se a senha gerada obedece todas as regras
    assert len(password) >= 8
    assert re.search(r"[a-z]", password)
    assert re.search(r"[A-Z]", password)
    assert re.search(r"[0-9]", password)
    assert re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)