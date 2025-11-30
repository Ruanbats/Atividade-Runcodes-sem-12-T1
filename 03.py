def temp(p_a, p_b):
    taxa_a = 0.02
    taxa_b = 0.03
    anos = 0
    
    if p_a > p_b:
        while p_b <= p_a:
            p_a += p_a * taxa_a
            p_b += p_b * taxa_b
            anos += 1
        temp = anos
    else:
        while p_a <= p_b:
            p_a += p_a * taxa_b
            p_b += p_b * taxa_a
            anos += 1
        temp = anos
    return temp


def main():
    #Entrada de dados.
    #Solicita ao usuário que digite dois valores, um valor para representar a variável população do país A(p_a) e outro valor para representar a variável população do país B(p_b).
    print('''Dado um país A, com taxa de natalidade de 2% ao ano, e um país B com uma taxa de natalidade de 3% ano.
Sabe-se que, atualmente, o país A tem população maior que o país B.
Digite a população de cada país e descubra o tempo necessário para que a população do país B ultrapasse a população do país A.''')
    print("População do país A:")
    p_a = int(input())
    print("População do país B:")
    p_b = int(input())
    
    #Processamento.
    #Chama a função, que realiza o cálculo de quanto tempo será necessário para que a população do país B ultrapasse a população do país A.
    anos = temp(p_a, p_b)

    #Saida de dados.
    #Mostra ao usuário o resultado do cáculo, o tempo necessário para a população do país B ultrapassar a população do país A.
    print(f"A população do país B irá ultrapassar a do país A em {anos} anos")

if __name__ == '__main__':
    main()

