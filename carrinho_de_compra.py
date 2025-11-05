valor_minimo_de_desconto = 100.00
taxa_desconto = 0.1

def exibir_menu_carinho():
    #Exibe o menu principal
 print('\n---Calculadora de carrinho de compras---')
 print('1. Adicionar preço de produto')
 print('2. Ver carrinho e calcular total')
 print('3. Esvaziar carinho')
 print('4. Sair')

def adiocionar_carinho(carrinho):
    #Adiciona um novo preço
    try:
    #Manipulação de dados
     preco_str = input('Digite o preço do produto (ex: 15.60) : ')
     preco = float(preco_str)

     if preco > 0:
        carrinho.append(preco)
        print(f'Produto de R$ {preco:.2f} adicionado')

     else:
        print('O preço deve er um valor positivo.')

    except ValueError:
     print('Erro!\n Isso não é um número válido. Tente novamente!')

def ver_carinho_e_total(carrinho):
    if not carrinho:
        print('O carrinho está vazio.')
        return

    print('\n--- Itens no carrinho ---')
    subtotal = 0.0

    for preco in carrinho:
        print(f'R$ {preco:.2f}')
        subtotal += preco

    print(f'\nSubtotal: R${subtotal:.2f}')
    total_a_pagar = subtotal

    if subtotal > valor_minimo_de_desconto:
       desconto = subtotal * taxa_desconto
       total_a_pagar = subtotal - desconto
       print(f'Desconto (10%): R$ {desconto:.2f}')
    else:
        print(f'Nenhum desconto aplicado (compre acima de R$100,00).')

    print(f'Total a  pagar: R$ {total_a_pagar:.2f}')

def esvaziar_carinho(carrinho):
    carrinho.clear()
    print('Carrinho esvaziado com sucesso.')

def main_carrinho():
    carrinho_de_carrinho = []
    while True:
        exibir_menu_carinho()
        opcao = input('Escolha uma opção (1 - 4): ')

        if opcao == '1':
            adiocionar_carinho(carrinho_de_carrinho)

        elif opcao == '2':
            ver_carinho_e_total(carrinho_de_carrinho)

        elif opcao == '3':
            esvaziar_carinho(carrinho_de_carrinho)

        elif opcao == '4':
            print("Saindo do programa")
            break # encerra o laço "while"

        else:
            print('Opção inválida. tente novamente!')

main_carrinho()
