def ext(pop_i):
    pop_atual = pop_i
    ano = 1600
    limite_pop = pop_i * 0.1
    
    while pop_atual >= limite_pop:
        n = (pop_atual * 0.01)
        m = (pop_atual * 0.06)
        pop_atual = (pop_atual + n - m)

        print(f"Ano:{ano}, Nascimentos:{round(n)}, Mortes:{round(m)}, População atual:{round(pop_atual)}")

        ano += 1

def main():
    #Entadra de dados.
    #Solicita que o usuário insira um valor para representar a variável população inicial dos dodôs em 1600(pop_i).
    print('''O dodô é uma ave não voadora, extinta atualmente, e que era endêmica da Ilha Maurítius, na costa leste da África.
A partir do ano 1600, durante cada ano, 6% dos animais dos animais vivos no começo do ano morreram e o número de animais nascidos
ao longo do ano que sobreviveram foi de 1% da população inicial.
Digite um valor para a população de aves no início do ano 1600 e descubra, anualmente, a partir do fim de 1600, o número de nascimentos,
mortes e o total da população por ano. O programa encerra sua execução quando a população total cai para menos de 10% da população original.''')
    print("População dos dodôs no inicio de 1600:")
    pop_i = int(input())

    #Processamento e saida de dados.
    #Chama a função, que realiza os cáculos até o progama ser encerrado.
    #Mostra ao usuário o resultado dos cáculos.O número de nascimentos dos dodôs, o número de mortes e a população total por ano, até o momento em que o progama é encerrado.
    extincao = ext(pop_i)
    
if __name__ == '__main__':
    main()

