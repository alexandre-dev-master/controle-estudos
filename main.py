import subprocess


def pausar_e_limpar():
    input("Pressione Enter para continuar...")
    subprocess.run("clear", check=False)

def cadastrar(itens):
    nome = input("Digite o nome: ")
    unidade = input("Digite a unidade: ")
    topico = {"Nome": nome, "Unidade": unidade}
    itens.append(topico)
    
    
def listar(itens):
    for numero, item in enumerate(itens, start=1):
        print(f"\n{numero}. {item["Nome"]} (unidade {item["Unidade"]})")
def remover(itens):
    listar(itens)
    item = input("Digite o número do item que deseja remover: ")
    if not item.isdigit():
        print("Digite apenas números")
    elif int(item) > len(itens) or int(item) <= 0:
        print (f"Digite um número de 1 a {len(itens)}")
    else:
        itens.pop(int(item)-1)

def agrupar_por_unidade(itens):
    grupos = {}
    for item in itens:
        chave = item["Unidade"]
        if chave not in grupos:
            grupos[chave] = []
        grupos[chave].append(item["Nome"])
    return grupos

def main():
    opc = ""
    itens = []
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
