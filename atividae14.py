#Yasmin Nathalin Miranda dos Santos - RM561365
#Thaissa Kailaine Siqueira Oliveira - RM566500
#Matheus Marques de Lima -            RM561324


def limpar_tela() -> None:
    # Esta linha verifica qual o Sistema Operacional está sendo usado antes de apagar a tela
    import os
    os.system("cls" if os.name == "nt" else "clear")





    # -- Exibe a estrutura de um dicionário passado por parâmetro
    # ---- Parâmetros:
    # ---- d: dicionário (que será analisado)
    # ------ Retorno: Nenhum
def exibe_estrutura(d: dict) -> None:
    # Captura os campos e tipos de cada key
    print("\nESTRUTURA:\n---------")
    for k, v in d.items():
    #exibe campos na tela
        print(f"Campo -> {k:8} : Tipo -> {type(v)}")
    print()




    # -- Verifica se possui elementos no dicionario
    # ---- Parâmetros:
    # ---- d: dicionário
    # ------ Retorno: Nenhum
def verificar_dicionario(d:dict) -> None:
    #percorre a lista, se ela tiver com conteudo ela é exibida na tela
    if len(d) != 0:
        exibe_estrutura(d)





    # -- Pede para o usuario selecionar a numeração de acordo com o tipo do seu campo
    # ---- Parâmetros:
    # ---- d: dicionário
    # ---- c:campo digitado
    # ------ Retorno: Nenhum
def adicionando_tipo(c:str,d:dict) -> None:
    while True:
        tipo = input(f"Tipo:\n1 -> {'str':8} \n2 -> {'int()':8}\n3 -> {'float()':8}\nEscolha: ")
        #se o input for diferente de 1,2 ou 3. Ele limpa a tela e te pergunta novamente.
        if tipo != "1" and tipo != "2" and tipo != "3":
            limpar_tela()
            print("Tipo inexistente!")
            continue

        # Analisa qual o tipo digitado e o cria
        else:
            match tipo:
                case "1":
                    d[c] = str()
                case "2":
                    d[c] = int()
                case "3":
                    d[c] = float()
        #Apos adicionado ele para a execução
            break






    # ---- Cria os campos e define os tipos dos campos de um dicionário
    # ---- Parâmetros:
    # ---- d: dicionário (que será criado)
    # ------ Retorno: Nenhum
def cria_dicionario(d: dict) -> None:
    while True:
        limpar_tela()
        verificar_dicionario(d)
        print("CRIANDO O DICIONARIO\n--------------------")
        # Captura os campos
        campo = input("\nPonto (.) para finalizar...\nCampo: ")
        # Se o campo for diferente de "." ele executa a função "Adicionar_tipo"
        if campo != '.':
            adicionando_tipo(campo,d)
        else:
        #o input sendo um "." dicionario criado com sucesso
            print("Dicionário criado!")
            break





    # ----Copia o dicionario e insere na tabela
    # ---- Parâmetros:
    # ---- t: lista
    # ---- d: dicionário
    # ------ Retorno: Nenhum
def inserir_tabela(t:list,d:dict) -> None:
    # Insere o registro na tabela
    t.append(d.copy())
    print()



    # ----Preenche registro de acordo com o campo digitado anteriormente
    # ---- Parâmetros:
    # ---- t: lista
    # ---- d: dicionário
    # ------ Retorno: Nenhum
def preenche_registro(t: list, d: dict) -> None:
    limpar_tela()
    print("\nPREENCHENDO OS REGISTROS:\n-------------------------")
    # Percorre o dicionario e de acordo com o valor que ira ser digitado ele adiciona no dicionario
    for k, v in d.items():
        match v:
            case str(): 
                d[k] = input(f"str   | {k:10} -> ")
            case int():
                d[k] = int(input(f"int   | {k:10} -> "))
            case float():
                d[k] = float(input(f"float | {k:10} -> "))
    #função inserir na tabela
    inserir_tabela(t,d)





    # ----Exibe tabela que o dicionario foi adicionado
    # ---- Parâmetros:
    # ---- t: lista
    # ------ Retorno: Nenhum
def exibe_tabela(t: list) -> None:
    limpar_tela()
    print("\nEXIBINDO A TABELA:\n-------------------")
    #Percorre o tabela e exibe os campos do dicionarioa que esta dentro da tabela
    for ind,registro in enumerate(t):
        #imprime a numeração do registro
        print(f"Registro {ind+1}")
        for k, v in registro.items():
            #imprime a chave e o valor do registro
            print(f"{k}{(15-len(k))*'.'}: {v}")
        print()

# Uso - PROGRAMA PRINCIPAL

# Cria as estruturas
tabela = []
dicionario = {}


escolha = 1
#Enquanto a escolha for diferente de 0, o meunu vai continuar aparecendo
while escolha != 0:

     print("1 - Criar estrutura do dicionario")
     print("2 - Listar a estrutura do dicionario")
     print("3 - Cadastrar registro (dicionario na tela)")
     print("4 - Exibe Registros")
     print("0 - Sair")
     escolha= int(input("Escolha:  "))
     match escolha:
         #se for igual o 0 ele para o laço
         case 0:
             break
         # se for igual o 1 ele executa a função para criar a estrutura
         case 1:
             cria_dicionario(dicionario)

         # se for igual o 2 ele executa a função para listar a estrura do dicionario e ele ja exibe os campos
         case 2:
             verificar_dicionario(dicionario)

         # se for igual o 3 ele executa a função para preencher a tabela
         case 3:
             preenche_registro(tabela,dicionario)
         # se for igual o 4 ele executa a função para Exibir os registros
         case 4:
             # Caso não tenha nenhum item na tabela ele ira exibir o menu novamente
             if len(tabela) != 0:
                 exibe_tabela(tabela)
             else:
                 print('Preencha a tabela antes...')











 
 