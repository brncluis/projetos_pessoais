import os

restaurantes = [{"nome" : "LL Sorvetes", "categoria" : "Sorveteria", "ativo" : False}, 
                {"nome" : "Pizzaria DaVinci", "categoria" : "Pizzaria", "ativo" : True}]

def exibir_nome_do_programa():
    """Exibe a mensagem inicial do programa"""

    print("""  
    𝑭𝑳𝑶𝑾 𝑬𝑿𝑷𝑹𝑬𝑺𝑺
      """)

def exibir_opcoes():
    """Essa função é responsável por exibir opções"""
    print("1. Cadastrar restaurante")
    print("2. Listar restaurante")
    print("3. Alternar status do restaurante")
    print("4. Sair")

def finalizar_app():
   """Essa função é responsável por finalizar o app"""
   exibir_subtitulo("𝐹𝐼𝑁𝐴𝐿𝐼𝑍𝐴𝑁𝐷𝑂 𝐴𝑃𝑃...")

def voltar_ao_menu_principal():
    """Essa função é responsável por voltar ao menu (main)"""
    input("\nDigite qualquer tecla para voltar ao menu principal: ")
    main()

def opcao_invalida():
    """Essa função é responsável por mostrar opção invalida"""
    print("Opção inválida!\n")
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    """Essa função é responsável por exibir as mensagens
    Apenas outputs: Limpa o terminal, exibe uma * para cada caractere subtexto
    """
    os.system("cls")
    linha = "*" * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    """Essa função é responsável por cadastrar um novo restaurante
    Inputs:
    - Nome restaurante
    - Categoria

    Output:
    - Adiciona um novo restaurante a lista de restaurantes
     
    """
    exibir_subtitulo("𝐶𝐴𝐷𝐴𝑆𝑇𝑅𝑂 𝑁𝑂𝑉𝑂𝑆 𝑅𝐸𝑆𝑇𝐴𝑈𝑅𝐴𝑁𝑇𝐸𝑆\n")
    nome_do_restaurante = input("Digite o nome do restaurante que deseja cadastrar: ")
    categoria = input(f"Digite a categoria do restaurante {nome_do_restaurante}: ")
    dados_do_restaurante = {"nome" : nome_do_restaurante, "categoria" : categoria, "ativo" :False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_do_restaurante} foi cadastrado com sucesso!!")
    voltar_ao_menu_principal()

def listar_restaurante():
    """Essa função lista o restaurante
    
    Output:
    -Nome dos restaurantes listados
    -ljust = espaçamento dos topicos
    -Exibição nome, categoria e status
    
    """

    exibir_subtitulo("𝐿𝐼𝑆𝑇𝐴𝑁𝐷𝑂 𝑅𝐸𝑆𝑇𝐴𝑈𝑅𝐴𝑁𝑇𝐸𝑆\n")
    print(f"{"Nome do restaurante".ljust(22)} | {"Categoria".ljust(20)} | {"Status"}\n")
    for restaurante in restaurantes:
        nome_restaurante = restaurante["nome"]
        categoria = restaurante["categoria"]
        ativo = "Aberto" if restaurante["ativo"] else "Fechado"
        print(f"- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}")
    voltar_ao_menu_principal()

def alternar_estado_do_restaurante():
    """Essa função é responsável alternar o estado do restaurante
    -Muda o valor de false (Fechado) para True(Aberto) de restaurantes novos
    -Alterna entre fechado e aberto
    """

    exibir_subtitulo("Alternando estado do restaurante")
    nome_restaurante = input("Digite o nome do restaurante que deseja alterar o estado: ")
    restaurante_encontrando = False 

    for restaurante in restaurantes:
        if nome_restaurante == restaurante["nome"]:
            restaurante_encontrando = True
            restaurante["ativo"] = not restaurante["ativo"]
            mensagem = f"O restaurante {nome_restaurante} foi ativado com sucesso" if restaurante["ativo"] else f"O restaurante {nome_restaurante} foi desativado com sucesso!"
            print(mensagem)
    
    if not restaurante_encontrando:
        print("O restaurante não foi encontrado")


    voltar_ao_menu_principal()

def escolher_opcao():
    """
    Lista de opções da tela inicial
    Try = evita que o codigo quebre e aciona o main()
    """


    try:
        opcao_escolhida = int(input("\nEscolha uma opção: \n"))


        if opcao_escolhida == 1: 
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurante()
        elif opcao_escolhida == 3:
            alternar_estado_do_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        main()
        
def main():
    """Tela inicial"""


    os.system("cls")
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == "__main__":
    main()