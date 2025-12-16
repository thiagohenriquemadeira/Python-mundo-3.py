Valor = []
cont = 0
Valor_entrada = 0
cont2 = 0
res = ''
while True:
    verdade = []
    Valor_entrada = int(input('Digite um valor: '))
    if cont > 0 :
        for cont2 in range(cont2,cont ,1):
            if Valor_entrada == Valor[cont2]:
                print(f'Valor duplicado! Não vou adicionar...')
                verdade.append(False)
                
            else:
                verdade.append(True)
        verdade2 = all(verdade)
        if verdade2 == True:
            Valor.append(Valor_entrada)
            print('Valor adicionado com sucesso...')   
    elif cont == 0:
        Valor.append(Valor_entrada)
        print('Valor adicionado com sucesso...')
    resposta = (input('Quer continuar [S/N] ').strip().upper()[0])
    cont += 1
    verdade2 = all(verdade)
    if verdade2 == False:
        cont -= 1
    if resposta == 'N':
        break
    cont2 = 0
print('=-' * 30)
Valor.sort()
print(f'Você digitou os valores {Valor}')
