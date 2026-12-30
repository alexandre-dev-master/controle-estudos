import subprocess
import json


def pausar_e_limpar():
    input("Pressione Enter para continuar...")
    subprocess.run("clear", check=False)

def cadastrar(itens):
    nome = pedir_nome()
    unidade = pedir_unidade()
    topico = {"Nome": nome, "Unidade": unidade}
    itens.append(topico)
    salvar_itens(itens)
    
    
    
def listar(itens):
    for numero, item in enumerate(itens, start=1):
        print(f"\n{numero}. {item["Nome"]} (unidade {item["Unidade"]})")

def remover(itens):
    if not itens:
        print("Não há tópicos a serem removidos")
        return
    while True:
        listar(itens)
        try:
            numero = int(input("Digite o número do item que deseja remover: "))
        except ValueError:
            print("Digite um número inteiro")
            continue
        if not 1 <= numero <= len(itens):
            print(f"Digite um número de 1 a {len(itens)}")
            continue
        itens.pop(numero - 1)
        salvar_itens(itens)
        return

def salvar_itens(itens):
    with open("itens.json", "w", encoding="utf-8") as arquivo:
        json.dump(itens, arquivo, ensure_ascii=False, indent=2)

def carregar():
    try:
        with open("itens.json", "r", encoding="utf-8") as arquivo:
            itens = json.load(arquivo)
        return itens
    except FileNotFoundError:
        return []
def agrupar_por_unidade(itens):
    grupos = {}
    for item in itens:
        chave = item["Unidade"]
        if chave not in grupos:
            grupos[chave] = []
        grupos[chave].append(item["Nome"])
    return grupos

def pedir_unidade():
    while True:
        try:
            unidade = int(input("Djgite a unidade: "))
            try:
                validar_unidade(unidade)
                return unidade
            except ValueError as erro:
                print(erro)
        except ValueError:
            print("Digite um número inteiro")

def validar_unidade(unidade):
    if not(0 <= unidade <= 10):
        raise ValueError("A unidade deve estar entre 0 e 10")

def validar_nome(nome):
    if not nome.strip():
        raise ValueError("Digite um nome válido")
def pedir_nome():
    while True:
        try:
            nome = input("Digite o nome: ")
            validar_nome(nome)
        except ValueError as erro:
            print(erro)
        else:
            return nome.strip()
    
def main():
    opc = ""
    itens = carregar()
    while (opc != "4"):
        print("1- Cadastrar\n2- Listar\n3- Remover item\n4- Sair\n")
        opc = input()
        match opc: 
            case "1":
                cadastrar(itens)
            case "2":
                listar(itens)
            case "3":
                remover(itens)
            case "4":
                pass
            case _:
                print("Digite uma opção válida")

        pausar_e_limpar()       

if __name__ == "__main__":
    main()
