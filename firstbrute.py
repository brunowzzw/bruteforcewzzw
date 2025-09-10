import itertools
import string
import hashlib
import time

# --- Configuração ---
# Senha com 5 caracteres e um símbolo
senha_correta = "ab1@3"

def gerar_hash(s):
    return hashlib.sha256(s.encode()).hexdigest()

senha_correta_hash = gerar_hash(senha_correta)

def testar_senha(tentativa):
    return gerar_hash(tentativa) == senha_correta_hash

# Caracteres permitidos: letras minúsculas, números e alguns símbolos
caracteres = string.ascii_lowercase + string.digits + "!@#"

# O tamanho máximo é o tamanho da senha correta
tamanho_maximo = 5

inicio = time.time()
encontrada = False

for tamanho in range(1, tamanho_maximo + 1):
    for tentativa in itertools.product(caracteres, repeat=tamanho):
        tentativa_str = ''.join(tentativa)
        
        print(f"Testando: {tentativa_str}")
        
        if testar_senha(tentativa_str):
            print(f"[✅] Senha encontrada: {tentativa_str}")
            encontrada = True
            break
    if encontrada:
        break

fim = time.time()
print(f"Tempo gasto: {fim - inicio:.2f} segundos")