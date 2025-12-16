valores = []
while True:
    valores.append(int(input('Digite un número: ')))
    while True:
        resp = str(input('Quer continuar? [S/N]'))
        if resp in 'NnSs':
            break
        else:
            print('Você digitou uma string invalida!')
    if resp in 'Nn':
        break
print('=-' * 30)
print(f'A lista completa é {valores}')
valores_pares = []
valores_impares = []
for cont in range(0,len(valores), 1):
    if valores[cont] % 2:
       valores_impares.append(valores[cont])
    else:
        valores_pares.append(valores[cont])
print(f'A lista de pares é {valores_pares}')
print(f'A lista de impares é {valores_impares}')