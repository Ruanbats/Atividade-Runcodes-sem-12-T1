def qnt_meses(valor_c):
    poupanca = 10000
    rend = 0.007
    infla = 0.004
    mes = 0

    while poupanca < valor_c:
        poupanca *= (1 + rend)
        valor_c *= (1 + infla)
        mes += 1
    return mes

def main():
    #Entrada de dados.
    #Solicita ao usuário que insira um valor para representar a váriavel valor do carro(valor_c).
    print('''Sabendo que você tem uma poupança de 10 mil reais, que rende 0,7% ao mês. E você deseja comprar um carro, mas o preço do carro sobe a taxa de 0,4% ao mês.
Digite o preço de um carro hoje e descubra em quantos meses, com o dinheiro dessa aplicação, você terá dinheiro suficiente para comprar o carro à vista.''')
    print("Valor do carro em R$:")
    valor_c = float(input().strip("R$"))
    
    #Processamento.
    #Chama a função, que realiza o cálculo de quantos meses são necessários para comprar o carro à vista.
    mes = qnt_meses(valor_c)
    
    #Saida de dados.
    #Mostra ao usuário o resultado do cálculo, quantos meses serão necessários para comprar o carro à vista.
    print(f"Serão necessários {mes} meses, para comprar o carro à vista.")

if __name__ == '__main__':
    main()
