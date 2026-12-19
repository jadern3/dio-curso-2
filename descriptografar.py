from cryptography.fernet import Fernet
import os       

def carregar_chave():
    return open("chave.key", "rb").read()   

def descriptografar_arquivo(nome_arquivo, chave):
    f = Fernet(chave)
    with open(nome_arquivo, "rb") as arquivo:
        dados_criptografados = arquivo.read()
    dados_descriptografados = f.decrypt(dados_criptografados)
    with open(nome_arquivo, "wb") as arquivo:
        arquivo.write(dados_descriptografados)

def encontrar_arquivos(diretorio):
    arquivos_para_descriptografar = []
    for root, dirs, files in os.walk(diretorio):
        for file in files:
            if file != "descriptografar.py" and not file.endswith(".key"):
                arquivos_para_descriptografar.append(os.path.join(root, file))
    return arquivos_para_descriptografar

def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos(".")
    for arquivo in arquivos:
        descriptografar_arquivo(arquivo, chave)
    print("Todos os arquivos foram descriptografados com sucesso!")

    if __name__ == "__main__":
        main()