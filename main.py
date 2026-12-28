import subprocess


def pausar_e_limpar():
    input("Pressione Enter para continuar...")
    subprocess.run("clear", check=False)

def cadastrar(itens):
    item = input("Digite o item a ser cadastrado: ")
    itens.append(item)
    return itens
    
def listar(itens):
    for numero, item in enumerate(itens, start=1):
        print(f"\n{numero}. {item}")
def main():
    opc = ""
    itens = []
    while (opc != "3"):
        print("1- Cadastrar\n2- Listar\n3- Sair\n")
        opc = input()
        match opc: 
            case "1":
                itens = cadastrar(itens)
                pausar_e_limpar()
            case "2":
                listar(itens)
                pausar_e_limpar()
            case "3":
                pausar_e_limpar()
            case _:
                print("Digite uma opção válida")
                pausar_e_limpar()

if __name__ == "__main__":
    main()
