def minutos(m_tartaruga):
    d_tartaruga = m_tartaruga
    d_lebre = 0
    m = 0

    while d_lebre < d_tartaruga:
        m += 1
        d_tartaruga += 1
        d_lebre += 10

    return m
        
def main():
    #Entrada de dados.
    #Solicita ao usuário que digite um valor para a váriavel metros, em que à tartaruga saiu a frente da lebre(m_tartaruga).
    print("Digite quantos metros a tartaruga sai à frente da lebre, e descubra quantos minutos levará até que a lebre alcance a tartaruga.")
    print("Metros que a tartaruga saiu à frente:")
    m_tartaruga = float(input().strip("metros, METROS"))
    
    #Processamento.
    #chama a função, que realiza o cálculo de quantos minutos levará para que a lebre alcance a tartaruga.
    min = minutos(m_tartaruga)
    
    #Saida de dados
    #Mostra ao usuário o resultado do cálculo, em quantos minutos a lebre alcançará a tartaruga.
    print(f"A lebre alcançará a tartaruga em {min} minutos.")

if __name__ == '__main__':
    main()
