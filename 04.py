def sorte(data):
    soma = 0
    i = 0
    while i < len(data):
        soma += int(data[i])
        i += 1
    return soma 

def main():
    #Entrada de dados.
    #Solicita ao usuário que insira um valor para representar a variável data de nascimento(data).
    print('''O número da sorte de uma pessoa é calculado somando os dígitos da sua data de nascimento.
Digite sua data de nascimento, no formado ddmmaaaa(um número inteiro com 8 dígitos), e descubra o seu número da sorte.''')
    print("Sua data de nascimento:")
    data = input()
    
    #Processamento.
    #Chama a função, que realiza o cálculo da soma dos dígitos.
    s = sorte(data)

    #Saida de dados.
    #Mostra ao usuário o resultado da soma realizada, seu número da sorte.
    print(f"Seu número da sorte é {s}")

if __name__ == '__main__':
    main()
