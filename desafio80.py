n = []
valor = 0
for cont in range(0, 5, 1):
    valor = int(input('Digite um valor: '))
    if cont == 0:
        n.append(valor)
        print('Adiciona ao final da lista...')
    else:
        if cont == 1:
            if n[0] > valor:
                n.insert(0, valor)
                print('Adicionado na posição 0 da lista')
            elif n[0] < valor:
                n.insert(1, valor)
                print('Adicionado na posição 1 da lista')
        elif cont == 2:
            if n[cont - 1] < valor:
                n.append(valor)
                print('Adiciona ao final da lista...')
            elif n[0] < valor < n[1]:
                n.insert(1, valor)
                print('Adicionado na posição 1 da lista')
            elif n[0] > valor:
                n.insert(0, valor)
                print('Adicionado na posição 0 da lista')
        elif cont >= 3:
            if n[cont - 1]  < valor:
                n.append(valor)
                print('Adiciona ao final da lista...')
            elif n[0] > valor:
                n.insert(0, valor)
                print('Adicionado na posição 0 da lista')
            for cont2 in range(0, cont, 1):
                if cont2 < 2:
                    if n[cont2] < valor < n[cont2 + 1]:
                        n.insert(cont2 + 1, valor)
                        print(f'Adicionado na posição {cont2 + 1} da lista')
print('=-' * 30)  
print(f'Os valores digitados em ordem foram {n}')
print('\n')    