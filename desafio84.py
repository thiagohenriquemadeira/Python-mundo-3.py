galera = []
valor = []
while True:
    valor.append(str(input('Nome: ')))
    valor.append(float(input('Peso: ')))
    galera.append(valor[:])
    valor.clear()
    while True:
        resp = str(input('Quer continuar [S/N]'))
        if resp in 'SsNn':
            break
        else:
            print('String invalida!')
            print('Digite de novo!')
    if resp in 'Nn':
        break
print('=-' * 30)
for cont in range(0, len(galera)):
    if cont == 0:
        maior_peso  = galera[cont][1]
        menor_peso = galera[cont][1]
    elif maior_peso < galera[cont][1]:
        maior_peso = galera[cont][1]
    elif menor_peso > galera[cont][1]:
        menor_peso = galera[cont][1]
maior_nome = []
menor_nome = []
for cont in range(0, len(galera)):
    if galera[cont][1] == maior_peso:
        maior_nome.append(galera[cont][0])
    if galera[cont][1] == menor_peso:
        menor_nome.append(galera[cont][0])
print(f'Ao todo, você cadastrou {len(galera)} pessoas.')
print(f'O maior peso foi de {maior_peso:.2f}kg. Peso de {maior_nome}')
print(f'O menor peso foi de {menor_peso:.2f}kg.Peso de {menor_nome}')